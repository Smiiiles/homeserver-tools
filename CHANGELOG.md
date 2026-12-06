# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.2] - 2026-12-03

### Fixed

- `qbit-speed-schedule.py` rounds full-speed limits to whole KiB. qBittorrent stores limits in KiB, so the old byte value never matched and the script rewrote both limits on every run.

## [1.1.1] - 2026-12-03

### Changed

- `gluetun-failover.py`, `gluetun-flap-alert.py` and `gluetun-deps-guard.py` put the machine's hostname in mail subjects and test mails instead of a hardcoded name, so alerts from a second server are labeled correctly. `gluetun-failover.py` mails are prefixed with the hostname too.

## [1.1.0] - 2026-11-30

### Added

- `kuma-setup.py` adds Uptime Kuma monitors and mail notifications through the API.
- `qbit-sync-prefs.py` copies the blocked-file list and tracker auto-append settings between qBittorrent instances.
- `qbit-trackers-guard.py` keeps tracker auto-append on.
- `backup-laptopserver.sh` backs up the second server's configs to an SMB share every night.

## [1.0.0] - 2026-11-30

### Added

- First tagged version of my home server scripts.

[unreleased]: https://github.com/Smiiiles/homeserver-tools/compare/v1.1.2...HEAD
[1.1.2]: https://github.com/Smiiiles/homeserver-tools/compare/v1.1.1...v1.1.2
[1.1.1]: https://github.com/Smiiiles/homeserver-tools/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/Smiiiles/homeserver-tools/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/Smiiiles/homeserver-tools/releases/tag/v1.0.0
