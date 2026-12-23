#!/usr/bin/env bash
# Compress a directory and delete old backups.
# Usage: sudo ./backup_manager.sh [source_dir] [backup_dir]
set -euo pipefail
umask 077   # new files are readable by their owner only

TARGET_DIR="${1:-/var/www}"
BACKUP_DIR="${2:-/var/backups/app_backups}"
RETENTION_DAYS="${RETENTION_DAYS:-7}"

[[ $EUID -eq 0 ]] || { echo "Error: run as root." >&2; exit 1; }
[[ -d $TARGET_DIR ]] || { echo "Error: $TARGET_DIR does not exist." >&2; exit 1; }

mkdir -p "$BACKUP_DIR"
chmod 700 "$BACKUP_DIR"

BACKUP_FILE="$BACKUP_DIR/backup_$(date +%Y-%m-%d_%H%M%S).tar.gz"

if ! tar -czf "$BACKUP_FILE" -C "$(dirname "$TARGET_DIR")" "$(basename "$TARGET_DIR")"; then
    rm -f "$BACKUP_FILE"   # never keep a partial archive
    echo "Backup failed." >&2
    exit 1
fi
echo "Backup written to $BACKUP_FILE"

find "$BACKUP_DIR" -type f -name 'backup_*.tar.gz' -mtime +"$RETENTION_DAYS" -delete
