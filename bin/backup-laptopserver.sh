#!/bin/bash
set -uo pipefail
DEST=/mnt/transfers/backups/laptopserver
KEEP=7
LOG=/var/log/backup-laptopserver.log
log() { echo "$(date '+%F %T') $*" >> "$LOG"; }
ls /mnt/transfers > /dev/null 2>&1 && findmnt -t cifs /mnt/transfers > /dev/null || { log "transfers share not mounted, skipped"; exit 1; }
mkdir -p "$DEST"
OUT="$DEST/laptopserver-$(date +%F).tar.gz"
tar --warning=no-file-changed -czf "$OUT" \
  --exclude='home/youruser/docker/*/logs' \
  --exclude='home/youruser/docker/prowlarr/config/logs.db*' \
  --exclude='home/youruser/docker/prowlarr/config/Definitions' \
  --exclude='home/youruser/docker/cross-seed/torrent_cache' \
  --exclude='home/youruser/docker/scrutiny/config/influxdb' \
  --exclude='home/youruser/docker/qbittorrent/config/qBittorrent/logs' \
  -C / home/youruser/docker etc/fail2ban/jail.d etc/homeserver-tools etc/cron.d/laptopserver-tools etc/NetworkManager/dispatcher.d/50-eth-wifi-failover 2>> "$LOG"
rc=$?
[ $rc -le 1 ] && log "ok $(du -h "$OUT" | cut -f1) $OUT" || log "tar failed rc=$rc"
ls -1t "$DEST"/laptopserver-*.tar.gz 2> /dev/null | tail -n +$((KEEP + 1)) | xargs -r rm -f
