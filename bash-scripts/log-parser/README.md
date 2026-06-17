# Server Log Analyzer & Threat Assessment Tool

A lightweight, headless shell script designed for rapid server health diagnostics, error auditing, and automated traffic threshold alerting. 

This utility parses standard combined log formats (such as Nginx or Apache access logs) to isolate infrastructure errors and identify anomalous client traffic behavior.

## Features

* **Error Code Auditing:** Filters and extracts client-side (4xx) and server-side (5xx) HTTP response anomalies.
* **Traffic Ingress Mapping:** Identifies resource consumption patterns by indexing the top 10 highest-volume source IP addresses.
* **Automated Threat Detection:** Evaluates incoming request volumes against a configurable limit. If an IP breaches the threshold, a critical warning is routed directly to the error stream.

## Code Blueprint & Concepts Proved

Writing this tool required handling core Linux systems concepts:
* **Stream Redirection & Isolation:** Harnessing `>&2` to ensure high-traffic alerts bypass normal diagnostic logs and float instantly to standard error streams.
* **Text Processing Pipelines:** Slicing raw unstructured string metrics by chaining `awk` matrix parsing, Extended Regular Expressions (`grep -E`), sequential ordering (`sort`), and frequency deduplication (`uniq -c`).
* **Live Buffer Trailing:** Piping continuous command line streams straight into a execution loop (`while read -r`) to parse high-volume arrays directly within volatile memory instead of disk storage.

## Usage

### Prerequisites
The script relies entirely on native POSIX binaries (`awk`, `grep`, `sort`, `uniq`). It assumes a standard Bash shell environment and requires root/sudo privileges to read protected web server logs under `/var/log/`.

### 1. Set Permissions
Before executing the script, grant it explicit executable permissions:
    chmod +x log_parser.sh