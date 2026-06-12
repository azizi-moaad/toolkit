# System Triage Utility

A lightweight, headless shell script designed for quick server health diagnostics, resource auditing, and automated disk space alerting. 

This utility acts as a non-intrusive baseline monitoring tool suitable for cron jobs or on-demand health reporting across standalone Linux environments.

## Features

* **Memory Auditing:** Extracts human-readable memory and swap statistics using `free -h`.
* **Process Isolation:** Identifies and outputs the top 5 resource-heavy processes actively consuming CPU capacity.
* **Storage Triage:** Dynamically loops through local physical filesystems (`/dev/*`), mapping usage capacities into structured visual columns.
* **Automated Alerting:** Evaluates disk utilization against a configurable threshold. If usage capacity is breached, a timestamped alert is written to the system log, and a physical warning is printed to the standard output.

## Code Blueprint & Concepts Proved

Writing this tool required handling core Linux systems concepts:
* **Stream Redirection & Isolation:** Separating `stdout` from `stderr` (`2>/dev/null`) to handle low-privilege runtime states gracefully.
* **Text Processing Pipeline:** Implementing multi-stage parsing strings utilizing `awk`, `grep -E` (regex logic), and `sed` to filter filesystem arrays without dumping temporary data objects onto the disk.
* **Raw Stream Evaluation:** Implementing `while read -r` constructs to loop reliably through changing text line iterations.

## Usage

### Prerequisites
The script relies entirely on native Linux core utilities (`df`, `free`, `ps`, `awk`, `sed`). It assumes a standard Bash shell environment.

### 1. Set Permissions
Before executing the script, grant it explicit executable permissions:
	chmod +x system_triage.sh
