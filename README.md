<h1 align="center">homeserver-tools</h1>

<p align="center">
  <a href="https://github.com/Smiiiles/homeserver-tools/releases/latest"><img src="https://img.shields.io/github/v/release/Smiiiles/homeserver-tools" alt="Latest release"></a>
  <a href="https://github.com/Smiiiles/homeserver-tools/stargazers"><img src="https://img.shields.io/github/stars/Smiiiles/homeserver-tools" alt="GitHub stars"></a>
  <a href="https://github.com/Smiiiles/homeserver-tools/commits/main"><img src="https://img.shields.io/github/last-commit/Smiiiles/homeserver-tools" alt="Last commit"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Smiiiles/homeserver-tools" alt="License"></a>
  <a href="https://ko-fi.com/smiiles"><img src="https://img.shields.io/badge/Ko--fi-support-FF5E5B?logo=kofi&logoColor=white" alt="Support on Ko-fi"></a>
</p>

Small scripts that keep a Fedora home server running: VPN health, backups, disk and GPU alerts, cleanup for qBittorrent and the *arr apps, and a few helpers around them. They go with [homeserver-stack](https://github.com/Smiiiles/homeserver-stack).

Each script is standalone. Read one before you run it, because the paths and ports are set for one specific server.

## Scripts

| Area | Scripts |
| --- | --- |
| VPN | `gluetun-deps-guard.py` recreates containers that lost gluetun's network after a gluetun restart. `gluetun-failover.py` switches VPN servers when the exit stops working. `gluetun-flap-alert.py` mails when gluetun keeps restarting. `airvpn-status` lists AirVPN servers in a country by load |
| Setup | `kuma-setup.py` adds an email notification and all monitors to a fresh Uptime Kuma through its API, plus a monitor of this server on the other server's Kuma (create the admin account in the browser first). `qbit-sync-prefs.py` copies the blocked-file list and tracker auto-append settings from one qBittorrent to another |
| Monitoring | `disk-alert` pushes disk usage to an Uptime Kuma push monitor. `gpu-reset-watchdog.sh` reboots when an amdgpu reset loses VRAM. `cc-bench.py` runs speedtests against servers in several countries. `htpc-status`, `htpc-status-http` |
| Backups | `backup-docker.sh`, `backup-misc.sh`, `FULL_OS_partition_backup.sh`. `backup-laptopserver.sh` backs up the second server's configs to the main server's SMB share and keeps 7 days |
| Server | `duckdns-update.sh`, `caddy-update.sh` (refreshes the GeoIP database and rebuilds Caddy), `warrior-rotate.sh` (rotates ArchiveTeam Warrior projects), `update_all_mods.sh` (tModLoader Workshop mods via steamcmd) |
| Library | `orphan-reaper.sh` quarantines video files Sonarr and Radarr don't know about. `fix-media-permissions.sh`. `tdarr-hardlink-requeue.py` requeues files Tdarr skipped while they still had hardlinks. `host-ffmpeg-wrapper.sh`, `host-ffprobe-wrapper.sh`. `jf-watched-report.py` lists watched media by size. `codec-relabel.py` fixes codec tokens in file names. `redl-check.py`, `redl-delete.py` check that watched media can be fetched again before deleting it |
| *arr apps | `arr-fail-dangerous.py` sets "fail downloads" for executables on all indexers. `anime-dub-tagger.sh` tags dubbed anime in Sonarr. `anime-sub-bypass.sh` force-grabs releases that a delay profile holds back. `sonarr-cf-dedupe.py` creates custom formats that cancel out overlapping release-group tiers |
| qBittorrent | `qbit-missing-reaper.py` removes torrents stuck on missing files. `qbit-trackers-guard.py` turns qBittorrent's public tracker auto-append back on if it gets switched off. `qbit-speed-schedule.py` switches speed limits by time of day. `qbit-tracker-stats.py`, `qbit-ratio-log.py` keep stats that survive removed torrents. `reseed`, `reseed-archive.py`, `reseed-watch.py` archive .torrent files and data fingerprints so a torrent can be verified and seeded again later |
| cross-seed | `cross-seed-bump.sh` moves the pinned image to the newest prerelease and rolls back if it fails to start. `cross-seed-cleanup.py` removes dead cross-seeds. `cross-seed-indexers.py` syncs Prowlarr's indexers into cross-seed |
| One Pace | `onepace-sync.py` adds new dubbed One Pace releases from the RSS feed to qBittorrent and links them into the library. `onepace-swap.py` swaps a full batch into the library. `muhn-sync.py` fills dub gaps from Muhn Pace via rclone |
| Dolphin | `unar-extract-here.sh`, `unar-extract-here-sub.sh`, `unar-extract-here-delete.sh`, `unar-extract-to.sh` |

## Config

Everything that was a secret or a local address has a placeholder now:

- API keys are `CHANGE_ME_API_KEY`. Put in your own Sonarr, Radarr or Prowlarr key.
- Service URLs point to `localhost`, since the scripts run on the server itself.
- Mail settings are read from `/etc/homeserver-tools/smtp.env` (`SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `MAIL_TO`).
- qBittorrent login is read from `/etc/onepace-sync/qbit.env` (`QB_USER`, `QB_PASS`). The scripts installed on the second server (see [homeserver-stack/laptopserver](https://github.com/Smiiiles/homeserver-stack/tree/main/laptopserver)) read it from `/etc/homeserver-tools/qbit.env` instead.
- `cross-seed-indexers.py`: `CROSS_SEED_EXCLUDE` is a comma-separated list of Prowlarr indexer names to skip.
- `muhn-sync.py`: `MUHN_FOLDER_ID` and `MUHN_WP_FOLDER_ID` are the Google Drive folder IDs.
- `onepace-swap.py`: `ONEPACE_HASH` is the infohash of the batch torrent.
- Paths like `/mnt/4tbhdd` and `/home/htpc/docker` match homeserver-stack. Change them to your own.

Cron jobs and systemd timers aren't included. Each script's own header and log path show how it's meant to be run.

## Notes

- Built for my own setup and fixed when I have time. Issues and pull requests are welcome. If something breaks, say which script, your distro and include its log output. That helps a lot when trying to reproduce it.

## Changelog

Every release is listed in [CHANGELOG.md](CHANGELOG.md), which follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Contributing

Bug reports, ideas and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to get started. Everyone taking part in the project is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Support

If it's useful to you, starring the repo or buying me a coffee on [Ko-fi](https://ko-fi.com/smiiles) helps keep it going.

Questions, bugs or feature requests: open an [issue](https://github.com/Smiiiles/homeserver-tools/issues), or email [smiles.foil072@passinbox.com](mailto:smiles.foil072@passinbox.com).

## License

MIT, see [LICENSE](LICENSE).

Written with Claude Opus 5.5 (Medium).
