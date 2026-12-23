#!/usr/bin/env python3
"""Delete old files from a directory when its disk is nearly full.

Dry run by default: nothing is deleted without --apply.
"""
import argparse
import os
import shutil
import sys
import time


def old_files(directory, days):
    """Yield regular files (not links) not modified for `days` days."""
    cutoff = time.time() - days * 86400
    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_file(follow_symlinks=False) and entry.stat().st_mtime < cutoff:
                yield entry.path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dir", default="/tmp")
    parser.add_argument("--threshold", type=float, default=80.0, help="disk usage percent")
    parser.add_argument("--days", type=int, default=7, help="minimum file age")
    parser.add_argument("--apply", action="store_true", help="really delete")
    args = parser.parse_args()

    if args.days < 1:
        parser.error("--days must be at least 1")
    if not os.path.isdir(args.dir):
        sys.exit(f"Error: {args.dir} is not a directory")

    # Measure the filesystem that holds the directory being cleaned
    usage = shutil.disk_usage(args.dir)
    percent = usage.used / usage.total * 100
    if percent < args.threshold:
        print(f"Disk at {percent:.1f}%, below {args.threshold}%. Nothing to do.")
        return

    failed = 0
    for path in old_files(args.dir, args.days):
        if not args.apply:
            print(f"Would delete {path}")
            continue
        try:
            os.remove(path)
            print(f"Deleted {path}")
        except OSError as error:
            print(f"Could not delete {path}: {error}", file=sys.stderr)
            failed += 1

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
