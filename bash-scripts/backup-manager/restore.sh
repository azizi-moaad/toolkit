#!/usr/bin/env bash
# Restore an archive into a directory.
# Usage: sudo ./restore.sh <archive.tar.gz> <destination_dir>
set -euo pipefail

[[ $# -eq 2 ]] || { echo "Usage: $0 <archive.tar.gz> <destination_dir>" >&2; exit 1; }
[[ -f $1 ]] || { echo "Error: archive $1 not found." >&2; exit 1; }

# Test that the archive is readable before writing anything
tar -tzf "$1" > /dev/null

mkdir -p "$2"
tar -xzf "$1" -C "$2"
echo "Restored $1 into $2"
