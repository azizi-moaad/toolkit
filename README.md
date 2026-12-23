# Toolkit

Small Linux administration scripts in Bash and Python. A learning project.

| Script | What it does | Example |
| --- | --- | --- |
| `bash-scripts/backup-manager/backup_manager.sh` | Compressed backup, 7-day retention | `sudo ./backup_manager.sh /etc` |
| `bash-scripts/backup-manager/restore.sh` | Restores an archive | `sudo ./restore.sh file.tar.gz /tmp/restore` |
| `bash-scripts/log-parser/log_parser.sh` | HTTP errors and busy IPs | `./log_parser.sh access.log 100` |
| `bash-scripts/system-triage/system_triage.sh` | Memory, CPU and disk report | `sudo ./system_triage.sh` |
| `python-scripts/disk-cleanup-tool/disk_cleanup.py` | Removes old files (dry run by default) | `./disk_cleanup.py --dir /var/tmp` |
| `python-scripts/service-monitor/service_monitor.py` | Checks web services | `./service_monitor.py` |
| `python-scripts/user-provisioner/user_provisioner.py` | Creates users (dry run by default) | `sudo ./user_provisioner.py users.txt --apply` |

Requirements: Linux, Bash and Python 3. No external packages.
