# Local Directory Backup Manager

A lightweight, headless shell script designed for automated local directory compression, secure historical backups, and rolling retention management.

This utility acts as a non-intrusive backup tool suitable for standalone Linux environments or automated cron execution.

## Features

* **Automated Compression:** Bundles target directories into timestamped `.tar.gz` archives on the fly.
* **Smart Path Trimming:** Changes directory context internally (`-C`) to prevent absolute file path nesting inside the archive.
* **Security Enforcement:** Drops permissions on the backup folder to `700` and locks the generated archives to `600` (root-only access).
* **Automated Purge:** Tracks down and removes historical archives older than a configurable retention threshold using filesystem hooks.

## Code Blueprint & Concepts Proved

Writing this tool required handling core Linux systems concepts:
* **Stream Redirection & Isolation:** Utilizing `>&2` to ensure critical execution errors instantly bypass standard log files and hit the terminal screen.
* **Dynamic Path Resolution:** Harnessing `dirname` and `basename` string substitution to extract execution parameters dynamically from target paths.
* **Inline Success Trapping:** Embedding core commands directly inside `if` conditionals to evaluate runtime exit statuses without polluting the script with temporary environment variables.

## Usage

### Prerequisites
The script requires root privileges to ensure it can access protected system directories and enforce restricted file permissions.

### 1. Set Permissions
Before executing the script, grant it explicit execution permissions:
    chmod +x backup_manager.sh