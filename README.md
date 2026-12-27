# Toolkit

Small Linux administration scripts in Bash and Python, plus PowerShell scripts for Windows. A learning project.

| Script | What it does | Example |
| --- | --- | --- |
| `bash-scripts/backup-manager/backup_manager.sh` | Compressed backup, 7-day retention | `sudo ./backup_manager.sh /etc` |
| `bash-scripts/backup-manager/restore.sh` | Restores an archive | `sudo ./restore.sh file.tar.gz /tmp/restore` |
| `bash-scripts/log-parser/log_parser.sh` | HTTP errors and busy IPs | `./log_parser.sh access.log 100` |
| `bash-scripts/system-triage/system_triage.sh` | Memory, CPU and disk report | `sudo ./system_triage.sh` |
| `python-scripts/disk-cleanup-tool/disk_cleanup.py` | Removes old files (dry run by default) | `./disk_cleanup.py --dir /var/tmp` |
| `python-scripts/service-monitor/service_monitor.py` | Checks web services | `./service_monitor.py` |
| `python-scripts/user-provisioner/user_provisioner.py` | Creates users (dry run by default) | `sudo ./user_provisioner.py users.txt --apply` |
| `powershell-scripts/New-UsersFromCsv.ps1` | Creates AD users from a CSV (needs `-Apply`) | `.\New-UsersFromCsv.ps1 -CsvPath .\users.csv -OU "OU=IT,OU=Users,OU=Corp,DC=corp,DC=internal" -Apply` |
| `powershell-scripts/Get-SystemReport.ps1` | Read-only Windows health report | `.\Get-SystemReport.ps1` |
| `powershell-scripts/Backup-Folder.ps1` | Zips a folder (needs `-Apply`) | `.\Backup-Folder.ps1 -Source C:\Data -Destination E:\Backups -Apply` |

Requirements: Linux, Bash and Python 3 for the Linux scripts; Windows PowerShell for the `.ps1` files.
