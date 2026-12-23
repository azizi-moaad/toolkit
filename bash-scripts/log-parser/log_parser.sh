#!/usr/bin/env bash
# Report errors and busy IPs from an Nginx or Apache access log.
# Usage: ./log_parser.sh [log_file] [threshold]
set -uo pipefail

LOG_FILE="${1:-/var/log/nginx/access.log}"
THRESHOLD="${2:-50}"

[[ -r $LOG_FILE ]] || { echo "Error: cannot read $LOG_FILE (missing, or try sudo)." >&2; exit 1; }
[[ $THRESHOLD =~ ^[0-9]+$ ]] || { echo "Error: threshold must be a number." >&2; exit 1; }

echo "--- LOG ANALYSIS: $LOG_FILE | $(date) ---"

printf '\n==> 4xx/5xx status codes (count, code):\n'
awk '$9 ~ /^[45][0-9][0-9]$/ {print $9}' "$LOG_FILE" | sort | uniq -c | sort -rn

ip_counts=$(awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -rn)

printf '\n==> Top 10 IPs:\n'
head -n 10 <<< "$ip_counts"

printf '\n==> IPs above %s requests:\n' "$THRESHOLD"
awk -v t="$THRESHOLD" '$1 > t {print "  ALERT: " $2 " made " $1 " requests"}' <<< "$ip_counts"
