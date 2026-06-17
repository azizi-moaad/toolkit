#!/bin/bash
# Quick server log analyzer for alerts and errors

LOG_FILE="/var/log/nginx/access.log"
THRESHOLD=50

if [ "$EUID" -ne 0 ]; then
    echo "Error: root access required to read system logs." >&2
    exit 1
fi

if [ ! -f "$LOG_FILE" ]; then
    echo "Error: log file $LOG_FILE not found." >&2
    exit 1
fi

echo "--- LOG ANALYSIS REPORT ($LOG_FILE) ---"
echo "Run date: $(date)"
echo ""

echo "==> Client & Server Errors (4xx/5xx):"
# Grab status code column, filter errors, count unique occurrences, sort high-to-low
awk '{print $9}' "$LOG_FILE" | grep -E '^(4|5)[0-9]{2}$' | sort | uniq -c | sort -rn
echo ""

echo "==> Top 10 Requesting IPs:"
# Grab IP column, count uniques, show top 10
awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -rn | head -n 10
echo ""

echo "==> Security Alerts (IPs exceeding $THRESHOLD requests):"
# Parse IPs, loop through them, and throw alerts to stderr if they cross threshold
awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -rn | while read -r count ip; do
    if [ "$count" -gt "$THRESHOLD" ]; then
        echo "  ALERT: IP $ip suspicious activity! Total requests: $count" >&2
    fi
done