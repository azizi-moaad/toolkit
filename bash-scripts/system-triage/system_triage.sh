#!/bin/bash
# Local server diagnostics and disk capacity alerting

THRESHOLD=80
LOG_FILE="/var/log/system_triage.log"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

echo "--- SYSTEM TRIAGE REPORT | $TIMESTAMP ---"

echo ""
echo "==> Memory & Swap Utilization:"
free -h
echo ""

echo "==> Top 5 CPU-Consuming Processes:"
ps aux --sort=-%cpu | awk 'NR<=6 {print $2, $3, $11}' | column -t
echo ""

echo "==> Disk Usage Analysis:"
# Show header first, then local filesystems
df -h | head -n 1
df -h | grep '^/dev/'

echo ""
echo "==> Storage Alert Scanning:"
# Parse space and mount point fields directly in the loop head to avoid subshells
df -h | grep '^/dev/' | awk '{print $5, $6}' | sed 's/%//' | while read -r usage mount; do
    if [ "$usage" -gt "$THRESHOLD" ]; then
        ALERT_MSG="[ALERT] $TIMESTAMP - Storage capacity breached on $mount ($usage%)"
        
        # Route to log or scream failure to stderr if permissions are blocked
        if echo "$ALERT_MSG" >> "$LOG_FILE" 2>/dev/null; then
            echo "  WARNING: High storage volume detected on $mount." >&2
        else
            echo "  WARNING: High storage volume on $mount (Log file write permission denied)." >&2
        fi
    fi
done

echo ""
echo "--- DIAGNOSTICS COMPLETE ---"