# Read-only health report for a Windows machine.
$os = Get-CimInstance Win32_OperatingSystem
"Report for $env:COMPUTERNAME - $(Get-Date)"
"OS: $($os.Caption)"
"Last boot: $($os.LastBootUpTime)"
"Free memory: {0:N1} of {1:N1} GB" -f ($os.FreePhysicalMemory / 1MB), ($os.TotalVisibleMemorySize / 1MB)

"`nDisks"
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" |
    Select-Object DeviceID,
        @{n = "SizeGB"; e = { [math]::Round($_.Size / 1GB, 1) } },
        @{n = "FreeGB"; e = { [math]::Round($_.FreeSpace / 1GB, 1) } } |
    Format-Table

"Automatic services that are not running"
Get-CimInstance Win32_Service -Filter "StartMode='Auto' AND State<>'Running'" |
    Select-Object Name, State | Format-Table
