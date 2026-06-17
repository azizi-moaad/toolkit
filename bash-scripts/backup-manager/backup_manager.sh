#!/bin/bash
# System backup script for cron automation

TARGET_DIR="/var/www"
BACKUP_DIR="/var/backups/app_backups"
RETENTION_DAYS=7

# Enforce root execution early
if [ "$EUID" -ne 0 ]; then
    echo "Fatal error: root privileges required." >&2
    exit 1
fi

# Ensure source folder exists before doing anything else
if [ ! -d "$TARGET_DIR" ]; then
    echo "Error: target folder $TARGET_DIR missing." >&2
    exit 1
fi

# Set up target destination on the fly
mkdir -p "$BACKUP_DIR" && chmod 700 "$BACKUP_DIR"

# Generate archive file
TIMESTAMP=$(date +"%Y-%m-%d_%H%M%S")
BACKUP_FILE="${BACKUP_DIR}/backup_${TIMESTAMP}.tar.gz"

echo "Starting backup for $TARGET_DIR..."
if tar -czf "$BACKUP_FILE" -C "$(dirname "$TARGET_DIR")" "$(basename "$TARGET_DIR")"; then
    chmod 600 "$BACKUP_FILE"
    echo "Backup written to $BACKUP_FILE"
else
    echo "Backup failed during compression." >&2
    exit 1
fi

# Drop old archives safely without checking counts first
echo "Cleaning up archives older than $RETENTION_DAYS days..."
find "$BACKUP_DIR" -type f -name "backup_*.tar.gz" -mtime +"$RETENTION_DAYS" -delete

echo "Backup execution finished successfully."