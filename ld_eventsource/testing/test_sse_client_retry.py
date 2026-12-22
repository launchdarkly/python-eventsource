import itertools
import threading
from time import sleep
from unittest.mock import patch

from ld_eventsource import *
from ld_eventsource.actions import *
from ld_eventsource.config import *
from ld_eventsource.testing.helpers import *


def test_retry_during_initial_connect_succeeds():
    mock = MockConnectStrategy(
        RejectConnection(HTTPStatusError(503)),
        RespondWithData("data: data1\n\n"),
        ExpectNoMoreRequests(),
    )
    with SSEClient(
        connect=mock,
        retry_delay_strategy=no_delay(),
        error_strategy=retry_for_status(503),
    ) as client:
        client.start()

        events = client.events
        event1 = next(events)
        assert event1.data == 'data1'


def test_retry_during_initial_connect_succeeds_then_fails():
    mock = MockConnectStrategy(
        RejectConnection(HTTPStatusError(503)),
        RejectConnection(HTTPStatusError(400)),
        ExpectNoMoreRequests(),
    )
    try:
        with SSEClient(
            connect=mock,
            retry_delay_strategy=no_delay(),
            error_strategy=retry_for_status(503),
        ) as client:
            client.start()
        raise Exception("expected exception, did not get one")
    except HTTPStatusError as e:
        assert e.status == 400


def test_events_iterator_continues_after_retry():
    mock = MockConnectStrategy(
        RespondWithData("data: data1\n\n"),
        RespondWithData("data: data2\n\n"),
        ExpectNoMoreRequests(),
    )
    with SSEClient(
        connect=mock,
        error_strategy=ErrorStrategy.always_continue(),
        retry_delay_strategy=no_delay(),
    ) as client:
        events = client.events

        event1 = next(events)
        assert event1.data == 'data1'

        event2 = next(events)
        assert event2.data == 'data2'


def test_all_iterator_continues_after_retry():
    initial_delay = 0.005
    mock = MockConnectStrategy(
        RespondWithData("data: data1\n\n"),
        RespondWithData("data: data2\n\n"),
        RespondWithData("data: data3\n\n"),
        ExpectNoMoreRequests(),
    )
    with SSEClient(
        connect=mock,
        error_strategy=ErrorStrategy.always_continue(),
        initial_retry_delay=initial_delay,
        retry_delay_strategy=RetryDelayStrategy.default(jitter_multiplier=None),
    ) as client:
        all = client.all

        item1 = next(all)
        assert isinstance(item1, Start)

        item2 = next(all)
        assert isinstance(item2, Event)
        assert item2.data == 'data1'

        item3 = next(all)
        assert isinstance(item3, Fault)
        assert item3.error is None
        assert client.next_retry_delay == initial_delay

        item4 = next(all)
        assert isinstance(item4, Start)

        item5 = next(all)
        assert isinstance(item5, Event)
        assert item5.data == 'data2'

        item6 = next(all)
        assert isinstance(item6, Fault)
        assert item6.error is None
        assert client.next_retry_delay == initial_delay * 2


def test_retry_delay_gets_reset_after_threshold():
    initial_delay = 0.005
    retry_delay_reset_threshold = 0.1
    mock = MockConnectStrategy(
        RespondWithData("data: data1\n\n"),
        RejectConnection(HTTPStatusError(503)),
    )
    with SSEClient(
        connect=mock,
        error_strategy=ErrorStrategy.always_continue(),
        initial_retry_delay=initial_delay,
        retry_delay_reset_threshold=retry_delay_reset_threshold,
        retry_delay_strategy=RetryDelayStrategy.default(jitter_multiplier=None),
    ) as client:
        assert client._retry_reset_baseline == 0
        all = client.all

        # Establish a successful connection
        item1 = next(all)
        assert isinstance(item1, Start)
        assert client._retry_reset_baseline != 0

        item2 = next(all)
        assert isinstance(item2, Event)
        assert item2.data == 'data1'

        # Stream is dropped and then fails to re-connect, resulting in backoff.
        item3 = next(all)
        assert isinstance(item3, Fault)
        assert client.next_retry_delay == initial_delay

        item4 = next(all)
        assert isinstance(item4, Fault)
        assert client.next_retry_delay == initial_delay * 2

        # Overshoot the threshold, because the clock can tick in ~15ms steps on Windows.
        sleep(retry_delay_reset_threshold * 1.5)

        # Which we see it does here
        item5 = next(all)
        assert isinstance(item5, Fault)
        assert client.next_retry_delay == initial_delay

        # And if we don't sleep long enough, it doesn't get reset.
        sleep(retry_delay_reset_threshold / 2)

        item6 = next(all)
        assert isinstance(item6, Fault)
        assert client.next_retry_delay == initial_delay * 2


def test_retry_delay_reset_ignores_wall_clock_step():
    initial_delay = 0.005
    mock = MockConnectStrategy(
        RespondWithData("data: data1\n\n"),
        RejectConnection(HTTPStatusError(503)),
    )
    # Each wall-clock read steps forward one hour.
    wall_clock = itertools.count(1_000_000_000, 3600)
    with patch('time.time', side_effect=lambda: next(wall_clock)), patch(
        'threading.Event.wait', return_value=False
    ):
        with SSEClient(
            connect=mock,
            error_strategy=ErrorStrategy.always_continue(),
            initial_retry_delay=initial_delay,
            retry_delay_reset_threshold=1000,
            retry_delay_strategy=RetryDelayStrategy.default(jitter_multiplier=None),
        ) as client:
            all = client.all
            assert isinstance(next(all), Start)
            assert isinstance(next(all), Event)
            assert isinstance(next(all), Fault)
            assert client.next_retry_delay == initial_delay

            # The connection lasted far less than the threshold, so the
            # backoff must not reset.
            assert isinstance(next(all), Fault)
            assert client.next_retry_delay == initial_delay * 2


def test_reconnect_delay_ignores_wall_clock_step():
    initial_delay = 0.05
    mock = MockConnectStrategy(
        RejectConnection(HTTPStatusError(503)),
        RespondWithData("data: data1\n\n"),
        ExpectNoMoreRequests(),
    )
    # Each wall-clock read steps back one hour.
    wall_clock = itertools.count(1_000_000_000, -3600)
    # The retry delay is waited out with Event.wait (so close() can interrupt it).
    with patch('time.time', side_effect=lambda: next(wall_clock)), patch(
        'threading.Event.wait', return_value=False
    ) as fake_wait:
        with SSEClient(
            connect=mock,
            error_strategy=retry_for_status(503),
            initial_retry_delay=initial_delay,
            retry_delay_strategy=RetryDelayStrategy.default(jitter_multiplier=None),
        ) as client:
            client.start()

    delays = [c.args[0] for c in fake_wait.call_args_list]
    assert len(delays) == 1
    assert 0 < delays[0] <= initial_delay


def test_old_connection_closed_on_fault_reconnect():
    # When a stream ends and the client reconnects, the old connection must be closed
    # (rather than left for garbage collection) before the new one is opened.
    closed = []

    class RespondAndTrackClose(MockConnectionHandler):
        def __init__(self, data, index):
            self.__data = data
            self.__index = index

        def apply(self) -> ConnectionResult:
            index = self.__index
            return ConnectionResult(
                stream=iter([bytes(self.__data, 'utf-8')]),
                closer=lambda: closed.append(index),
            )

    mock = MockConnectStrategy(
        RespondAndTrackClose("data: data1\n\n", 0),
        RespondAndTrackClose("data: data2\n\n", 1),
        ExpectNoMoreRequests(),
    )
    with SSEClient(
        connect=mock,
        error_strategy=ErrorStrategy.always_continue(),
        retry_delay_strategy=no_delay(),
    ) as client:
        events = client.events

        event1 = next(events)
        assert event1.data == 'data1'

        # Reading data2 requires the first stream to end and the client to reconnect;
        # the first connection must have been closed as part of that reconnect.
        event2 = next(events)
        assert event2.data == 'data2'
        assert closed == [0]


def test_can_interrupt_and_restart_stream():
    initial_delay = 0.005
    mock = MockConnectStrategy(
        RespondWithData("data: data1\n\ndata: data2\n\n"),
        RespondWithData("data: data3\n\n"),
        ExpectNoMoreRequests(),
    )
    with SSEClient(
        connect=mock,
        error_strategy=ErrorStrategy.always_continue(),
        initial_retry_delay=initial_delay,
        retry_delay_strategy=RetryDelayStrategy.default(jitter_multiplier=None),
    ) as client:
        all = client.all

        item1 = next(all)
        assert isinstance(item1, Start)

        item2 = next(all)
        assert isinstance(item2, Event)
        assert item2.data == 'data1'

        client.interrupt()
        assert client.next_retry_delay == initial_delay

        item3 = next(all)
        assert isinstance(item3, Fault)

        item4 = next(all)
        assert isinstance(item4, Start)

        item5 = next(all)
        assert isinstance(item5, Event)
        assert item5.data == 'data3'


def test_close_interrupts_retry_delay_without_reconnecting():
    # Spec RETRY 1.10.1/1.10.2.1, DATASYSTEM 1.2.13: close() must cut short a pending
    # retry wait, and the client must not make another connection attempt afterwards.
    mock = MockConnectStrategy(
        RejectConnection(HTTPStatusError(503)),
        ExpectNoMoreRequests(),
    )
    client = SSEClient(
        connect=mock,
        initial_retry_delay=30,
        retry_delay_strategy=RetryDelayStrategy.default(jitter_multiplier=0),
        error_strategy=ErrorStrategy.always_continue(),
    )
    actions = client.all
    fault = next(actions)
    assert isinstance(fault, Fault)
    assert client.next_retry_delay == 30

    results = []

    def read_next():
        results.append(next(actions, None))

    reader = threading.Thread(target=read_next)
    reader.start()
    sleep(0.1)  # let the reader enter the retry wait
    client.close()
    reader.join(timeout=2)

    assert not reader.is_alive(), "close() did not interrupt the retry wait"
    # The generator ends instead of yielding a Fault from a second connection attempt.
    assert results == [None]
