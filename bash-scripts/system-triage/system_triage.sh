#!/usr/bin/env bash
# system_triage: Quick server health diagnostics and disk alerting
# Usage: ./system_triage.sh

THRESHOLD=80
LOG_FILE="/var/log/system_triage.log"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

echo "=== SYSTEM TRIAGE REPORT | $TIMESTAMP ==="

# --- Memory ---
echo -e "\n[+] Memory Utilization:"
free -h | awk '
    NR==1 {print "      " $1 "       " $2 "       " $3}
    NR==2 {print "Mem:  " $2 "       " $3 "       " $4}
    NR==3 {print "Swap: " $2 "       " $3}
'

# --- CPU Processes ---
echo -e "\n[+] Top 5 CPU-Consuming Processes:"
echo "PID    %CPU  COMMAND"
ps aux --sort=-%cpu | awk 'NR>1 && NR<=6 {printf "%-6s %-5s %-20s\n", $2, $3, $11}'

# --- Storage & Alerting ---
echo -e "\n[+] Disk Usage Analysis:"
echo "Filesystem      Size  Used  Avail  Use%"

df -h | grep -E '^/dev/' | while read -r line; do
    echo "$line" | awk '{printf "%-15s %-5s %-5s %-6s %-s\n", $1, $2, $3, $5, $6}'
    
    DISK_USAGE=$(echo "$line" | awk '{print $5}' | sed 's/%//')
    MOUNT_POINT=$(echo "$line" | awk '{print $6}')
    
    if [ "$DISK_USAGE" -gt "$THRESHOLD" ]; then
        ALERT_MSG="[ALERT] $TIMESTAMP - $MOUNT_POINT is at ${DISK_USAGE}%"
        
        if echo "$ALERT_MSG" >> "$LOG_FILE" 2>/dev/null; then
            echo -e "  \033[0;31m! WARNING: High usage on $MOUNT_POINT. Alert logged.\033[0m"
        else
            echo -e "  \033[0;31m! WARNING: High usage on $MOUNT_POINT. (Log write failed).\033[0m"
        fi
    fi
done

echo -e "\n=== REPORT COMPLETE ==="
