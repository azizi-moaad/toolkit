# Zip a folder. Writes nothing without -Apply.
# Note: Compress-Archive skips hidden files and is not suited to very large folders.
param(
    [Parameter(Mandatory)][string]$Source,
    [Parameter(Mandatory)][string]$Destination,
    [switch]$Apply
)

if (-not (Test-Path $Source -PathType Container)) { throw "Source folder not found: $Source" }
$leaf = Split-Path $Source -Leaf
$zip = Join-Path $Destination "${leaf}_$(Get-Date -Format yyyy-MM-dd_HHmmss).zip"

if (-not $Apply) { "Would back up $Source to $zip"; return }

New-Item -ItemType Directory -Force $Destination -ErrorAction Stop | Out-Null
Compress-Archive -Path $Source -DestinationPath $zip -ErrorAction Stop
"Backup written to $zip"
