# Security policy

## Supported versions

Only the latest release gets fixes.

## Scope

This covers the scripts and configs in this repository, especially firewall, VPN and network handling, destructive file operations and credential handling.

Report vulnerabilities in Fedora, Docker, systemd, gluetun, qBittorrent or the *arrs to those projects instead, unless the issue comes from how a script here interacts with them.

## Verifying releases

No compiled binaries are shipped. Release archives include GitHub build provenance attestations and a `SHA256SUMS` file.

- **Attestation:** `gh attestation verify <file> -R Smiiiles/homeserver-tools`
- **Checksum:** compare the file's SHA-256 hash against `SHA256SUMS` on the release page

## Reporting a vulnerability

Please don't open a public issue. Use one of these instead:

- **GitHub:** open the Security tab and click Report a vulnerability. This creates a private advisory that only you and I can see.
- **Email:** smiles.foil072@passinbox.com

Include what's affected, how to reproduce it and what an attacker could do with it. Confirmed issues get fixed in a new release, and you get credited in the advisory unless you'd rather stay anonymous.
