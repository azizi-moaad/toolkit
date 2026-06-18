#!/usr/bin/env python3
"""
Automated root partition storage triage and volatile tmp purging utility.
"""

import os
import sys
import shutil
import logging

THRESHOLD = 80.0
TARGET_DIR = "/tmp"

# Minimal operational logging layout
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def purge_volatile_cache():
    # Enforce administrative privileges to ensure complete directory stream deletion
    if os.getuid() != 0:
        logging.error("Root privileges required to execute storage purging routines.")
        sys.exit(1)

    try:
        # Evaluate root partition metrics
        usage = shutil.disk_usage("/")
        usage_pct = (usage.used / usage.total) * 100
        
        if usage_pct < THRESHOLD:
            logging.info(f"Root storage allocation nominal at {usage_pct:.1f}%. No action taken.")
            sys.exit(0)
            
        logging.warning(f"Root storage threshold breached at {usage_pct:.1f}%. Initializing purge on {TARGET_DIR}...")
        
        # Walk and clear directory items safely without removing the base directory mount point
        for entry in os.scandir(TARGET_DIR):
            try:
                if entry.is_file() or entry.is_symlink():
                    os.remove(entry.path)
            except Exception as e:
                logging.error(f"Failed to remove volatile file {entry.name}: {e}")
                
        logging.info("Targeted storage purge complete.")
        
    except Exception as e:
        logging.error(f"Catastrophic failure during storage triage: {e}")
        sys.exit(1)

if __name__ == "__main__":
    purge_volatile_cache()