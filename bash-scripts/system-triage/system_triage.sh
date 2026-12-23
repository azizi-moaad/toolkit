#!/usr/bin/env bash
# Quick health report with disk usage alerts.
# Usage: ./system_triage.sh   (sudo to write the log file)
set -uo pipefail

THRESHOLD="${THRESHOLD:-80}"
LOG_FILE="${LOG_FILE:-/var/log/system_triage.log}"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

echo "--- SYSTEM TRIAGE | $TIMESTAMP ---"

printf '\n==> Memory and swap:\n'
free -h

printf '\n==> Top 5 processes by CPU:\n'
ps -eo pid,pcpu,pmem,comm --sort=-pcpu | head -n 6

# -P keeps one line per filesystem; skip memory and read-only image mounts
disks=$(df -P -h -x tmpfs -x devtmpfs -x squashfs -x overlay 2>/dev/null)
[[ -n $disks ]] || disks=$(df -P -h)

printf '\n==> Disk usage:\n%s\n' "$disks"

printf '\n==> Storage alerts (above %s%%):\n' "$THRESHOLD"
tail -n +2 <<< "$disks" | while read -r _ _ _ _ usage mount; do
    usage=${usage%\%}
    [[ $usage =~ ^[0-9]+$ ]] || continue
    if (( usage > THRESHOLD )); then
        msg="[ALERT] $TIMESTAMP - $mount is at $usage%"
        echo "  $msg"
        { echo "$msg" >> "$LOG_FILE"; } 2>/dev/null || echo "  (could not write $LOG_FILE)" >&2
    fi
done
