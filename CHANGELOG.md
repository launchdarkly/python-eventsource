# Change log

All notable changes to the LaunchDarkly SSE Client for Python will be documented in this file. This project adheres to [Semantic Versioning](http://semver.org).

## [1.8.0](https://github.com/launchdarkly/python-eventsource/compare/1.7.4...1.8.0) (2026-12-22)


### Features

* Support restart and server-directed-shutdown-request in SSE contract test services ([#82](https://github.com/launchdarkly/python-eventsource/issues/82)) ([a0c060e](https://github.com/launchdarkly/python-eventsource/commit/a0c060e6871d4e85dc1b17e441170eb87bf666ab))


### Bug Fixes

* Stop the sync SSEClient from reconnecting after close() ([#93](https://github.com/launchdarkly/python-eventsource/issues/93)) ([f1258af](https://github.com/launchdarkly/python-eventsource/commit/f1258af8248d5058751265d15ed43b590d86080e))

## [1.7.4](https://github.com/launchdarkly/python-eventsource/compare/1.7.3...1.7.4) (2026-10-19)


### Bug Fixes

* Prevent long reconnect delays or skipped backoff after a system clock change ([#80](https://github.com/launchdarkly/python-eventsource/issues/80)) ([edf5946](https://github.com/launchdarkly/python-eventsource/commit/edf59465b3d75b6ae79a400012d8564cce34bb33))

## [1.7.3](https://github.com/launchdarkly/python-eventsource/compare/1.7.2...1.7.3) (2026-09-17)


### Bug Fixes

* avoid quadratic buffering of long SSE lines ([#76](https://github.com/launchdarkly/python-eventsource/issues/76)) ([8ede399](https://github.com/launchdarkly/python-eventsource/commit/8ede39958b215653eda8ec7ca29e00d6421e3287))

## [1.7.2](https://github.com/launchdarkly/python-eventsource/compare/1.7.1...1.7.2) (2026-07-22)


### Bug Fixes

* Close streaming connections deterministically where the platform allows ([#74](https://github.com/launchdarkly/python-eventsource/issues/74)) ([90a7045](https://github.com/launchdarkly/python-eventsource/commit/90a7045f3f112a2c48d68fcab2cfda770d4187c3))

## [1.7.1](https://github.com/launchdarkly/python-eventsource/compare/1.7.0...1.7.1) (2026-06-25)


### Bug Fixes

* Correct pool ownership and close pooled connections synchronously ([#72](https://github.com/launchdarkly/python-eventsource/issues/72)) ([498d10e](https://github.com/launchdarkly/python-eventsource/commit/498d10ea157c896168b1447a669b0ae782070d83))

## [1.7.0](https://github.com/launchdarkly/python-eventsource/compare/1.6.0...1.7.0) (2026-06-22)


### Features

* Drop support for Python 3.9 ([b824014](https://github.com/launchdarkly/python-eventsource/commit/b8240149f437bef6033209862a04aa274f0fe729))

## [1.6.0](https://github.com/launchdarkly/python-eventsource/compare/1.5.1...1.6.0) (2026-06-22)


### Features

* Add experimental AsyncSSEClient with aiohttp-based async/await support ([574c673](https://github.com/launchdarkly/python-eventsource/commit/574c67384a64a60a251cf3f360c879cbaedc5e74))


### Bug Fixes

* Close the connection client on SSEClient.close() ([10f73ae](https://github.com/launchdarkly/python-eventsource/commit/10f73ae1f23b0b41d875e5bcdaa73755065b3686))
* Update last_event_id as each event is yielded ([10f73ae](https://github.com/launchdarkly/python-eventsource/commit/10f73ae1f23b0b41d875e5bcdaa73755065b3686))

## [1.5.1](https://github.com/launchdarkly/python-eventsource/compare/1.5.0...1.5.1) (2026-01-23)


### Bug Fixes

* Update document link and fix doc build failure ([#55](https://github.com/launchdarkly/python-eventsource/issues/55)) ([260ddc9](https://github.com/launchdarkly/python-eventsource/commit/260ddc94c859e38dfc8f666bc8607d4714b102a8))

## [1.5.0](https://github.com/launchdarkly/python-eventsource/compare/1.4.0...1.5.0) (2025-11-07)


### Features

* Provide access to HTTP headers on success or error ([#53](https://github.com/launchdarkly/python-eventsource/issues/53)) ([b83f356](https://github.com/launchdarkly/python-eventsource/commit/b83f35676740f84577376fa5d2e8c11c84839699))

## [1.4.0](https://github.com/launchdarkly/python-eventsource/compare/1.3.0...1.4.0) (2025-11-03)


### Features

* Support dynamic query parameters on reconnect ([#51](https://github.com/launchdarkly/python-eventsource/issues/51)) ([d09ca93](https://github.com/launchdarkly/python-eventsource/commit/d09ca936a0d15f937cafd91deb11963d5f281813))

## [1.3.0](https://github.com/launchdarkly/python-eventsource/compare/1.2.4...1.3.0) (2025-06-26)


### ⚠ BREAKING CHANGES

* Drop support for Python 3.8 (eol 2024-10-07) ([#49](https://github.com/launchdarkly/python-eventsource/issues/49))

### Features

* Drop support for Python 3.8 (eol 2024-10-07) ([#49](https://github.com/launchdarkly/python-eventsource/issues/49)) ([a57558e](https://github.com/launchdarkly/python-eventsource/commit/a57558eaa8eb350be3bc6d31ac44cb2f47e778ed))

## [1.2.4](https://github.com/launchdarkly/python-eventsource/compare/1.2.3...1.2.4) (2025-05-29)


### Bug Fixes

* Catch all response.shutdown exceptions ([#45](https://github.com/launchdarkly/python-eventsource/issues/45)) ([cd7262e](https://github.com/launchdarkly/python-eventsource/commit/cd7262e4a506f49e1c55ab3624855df3e5954d8d))

## [1.2.3](https://github.com/launchdarkly/python-eventsource/compare/1.2.2...1.2.3) (2025-05-29)


### Bug Fixes

* Replace deprecated ssl.wrap_socket usage ([#42](https://github.com/launchdarkly/python-eventsource/issues/42)) ([34510b6](https://github.com/launchdarkly/python-eventsource/commit/34510b697d05fd037cb00a49ad9c5da1d62bfb45))

## [1.2.2](https://github.com/launchdarkly/python-eventsource/compare/1.2.1...1.2.2) (2025-02-28)


### Bug Fixes

* Fix SSE delay reset handling ([#39](https://github.com/launchdarkly/python-eventsource/issues/39)) ([fd401b5](https://github.com/launchdarkly/python-eventsource/commit/fd401b5348a8a62b18b823bf9c0dbaf5001a7285))

## [1.2.1](https://github.com/launchdarkly/python-eventsource/compare/1.2.0...1.2.1) (2024-12-23)


### Bug Fixes

* Ensure blocking read stream can be shutdown ([#37](https://github.com/launchdarkly/python-eventsource/issues/37)) ([58c4702](https://github.com/launchdarkly/python-eventsource/commit/58c4702f0920c0df1d188f79ec8b9fc018f00ae1))

## [1.2.0](https://github.com/launchdarkly/python-eventsource/compare/1.1.1...1.2.0) (2024-04-04)


### Features

* Drop support for python 3.7 [#30](https://github.com/launchdarkly/python-eventsource/issues/30) ([4372af2](https://github.com/launchdarkly/python-eventsource/commit/4372af2c77fde7085964f28ceacda4a41ad32fc7))


### Bug Fixes

* Move tests under ld_eventsource namespace ([#29](https://github.com/launchdarkly/python-eventsource/issues/29)) ([74a41db](https://github.com/launchdarkly/python-eventsource/commit/74a41dbef437cb9fc4b0b66f3ac80585917ab856))


### Documentation

* Fix broken formatting ([#27](https://github.com/launchdarkly/python-eventsource/issues/27)) ([eb8fbd2](https://github.com/launchdarkly/python-eventsource/commit/eb8fbd28ea354286a5245e9b275b7ac38811acfd))

## [1.1.1](https://github.com/launchdarkly/python-eventsource/compare/1.1.0...1.1.1) (2024-03-01)


### Bug Fixes

* **deps:** Bump jsonpickle to fix CVE-2020-22083 ([#23](https://github.com/launchdarkly/python-eventsource/issues/23)) ([3487311](https://github.com/launchdarkly/python-eventsource/commit/3487311a768cb557d39d8aa2dc57b569d9a55b0c))
* Raise minimum urllib3 package to 1.26.0 ([#26](https://github.com/launchdarkly/python-eventsource/issues/26)) ([ca5408d](https://github.com/launchdarkly/python-eventsource/commit/ca5408dc822ec8e9b8ac6674c3e72f5b84954ac0)), closes [#25](https://github.com/launchdarkly/python-eventsource/issues/25)


### Documentation

* Add status badge ([#19](https://github.com/launchdarkly/python-eventsource/issues/19)) ([777330b](https://github.com/launchdarkly/python-eventsource/commit/777330b303641bbe3983d2599ceb82a098d2ab98))
* Fix GH pages rendering of published docs ([#21](https://github.com/launchdarkly/python-eventsource/issues/21)) ([0a7ae7a](https://github.com/launchdarkly/python-eventsource/commit/0a7ae7ab967f1bbc374f572f799c4347703ac1c8))

## [1.1.0](https://github.com/launchdarkly/python-eventsource/compare/1.0.1...1.1.0) (2023-11-16)


### Features

* Expand support to include urllib3 v2 ([#15](https://github.com/launchdarkly/python-eventsource/issues/15)) ([340ff73](https://github.com/launchdarkly/python-eventsource/commit/340ff73f211bf6d98d5582baef8096a4a8b0c74d))

## [1.0.1] - 2023-01-04
### Fixed:
- Fixed packaging error that made installs fail.

## [1.0.0] - 2023-01-04
Initial release.
