#!/usr/bin/env python3
"""
Lightweight service availability and response time monitor.
Reads targets from a JSON file and evaluates HTTP status codes.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

CONFIG_FILE = "services.json"
TIMEOUT = 5  # seconds

def load_targets():
    """Loads the list of target URLs to monitor."""
    if not os.path.exists(CONFIG_FILE):
        # Create a default config if it doesn't exist so the user has an template
        default_config = {
            "monitored_services": [
                {"name": "Google DNS", "url": "https://dns.google"},
                {"name": "GitHub API", "url": "https://api.github.com"},
                {"name": "Invalid Test Site", "url": "https://this-is-a-fake-domain-test.com"}
            ]
        }
        with open(CONFIG_FILE, "w") as f:
            json.dump(default_config, f, indent=4)
        print(f"[!] Created default configuration file: {CONFIG_FILE}")
        print("[!] Please edit this file to add your own endpoints.\n")
    
    with open(CONFIG_FILE, "r") as f:
        return json.load(f).get("monitored_services", [])

def check_service(name, url):
    """Performs a GET request and measures the response latency."""
    start_time = time.time()
    
    # We use a standard browser User-Agent because some servers block the default Python one
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    req = urllib.request.Request(url, headers=headers)
    
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            latency = (time.time() - start_time) * 1000  # Convert to milliseconds
            status = response.getcode()
            return True, status, f"{latency:.2f}ms"
            
    except urllib.error.HTTPError as e:
        # The server responded, but with an error code (e.g., 404, 500)
        return False, e.code, "N/A"
    except urllib.error.URLError as e:
        # The server couldn't be reached at all (DNS failure, network down)
        return False, "CONNECTION_FAILURE", "N/A"
    except Exception as e:
        # Catch-all for timeouts or unexpected runtime glitches
        return False, "UNKNOWN_ERROR", "N/A"

def main():
    print(f"--- SERVICE AVAILABILITY REPORT | {time.strftime('%Y-%m-%d %H:%M:%S')} ---")
    
    targets = load_targets()
    if not targets:
        print("Error: No monitoring targets found in configuration.")
        sys.exit(1)
        
    failed_services = []

    for target in targets:
        name = target.get("name", "Unknown Service")
        url = target.get("url")
        
        if not url:
            print(f"[WARN] Skipping service '{name}': Missing URL parameter.")
            continue
            
        success, status, latency = check_service(name, url)
        
        if success:
            print(f"  [ONLINE] {name:<18} | Status: {status} | Latency: {latency}")
        else:
            print(f"  [FAILED] {name:<18} | Error: {status}")
            failed_services.append((name, url, status))
            
    print("\n--- MONITORING COMPLETE ---")
    
    # Trigger system exit code 1 if any core infrastructure failed (useful for automation alerts)
    if failed_services:
        print(f"\n[ALERT] {len(failed_services)} service(s) are currently unreachable!", file=sys.stderr)
        sys.exit(1)
    else:
        print("\nAll monitored services are operating normally.")
        sys.exit(0)

if __name__ == "__main__":
    main()