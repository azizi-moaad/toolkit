#!/usr/bin/env python3
"""Check that web services answer, and measure their response time.

Usage: service_monitor.py [config.json]
Exits with code 1 if any service fails.
"""
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_CONFIG = Path(__file__).with_name("services.json")
TIMEOUT = 5  # seconds
EXAMPLE = {
    "monitored_services": [
        {"name": "GitHub", "url": "https://github.com"},
        {"name": "Google DNS", "url": "https://dns.google"},
    ]
}


def load_targets(path):
    if not path.exists():
        path.write_text(json.dumps(EXAMPLE, indent=4))
        print(f"Created example config: {path}")
    try:
        return json.loads(path.read_text()).get("monitored_services", [])
    except json.JSONDecodeError as error:
        sys.exit(f"Error: {path} is not valid JSON: {error}")


def check_service(url):
    """Return (ok, status, latency text)."""
    start = time.perf_counter()
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "service-monitor"})
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            latency = (time.perf_counter() - start) * 1000
            return True, response.status, f"{latency:.0f} ms"
    except urllib.error.HTTPError as error:  # server answered with an error
        return False, error.code, "-"
    except (urllib.error.URLError, TimeoutError, OSError) as error:  # unreachable
        return False, getattr(error, "reason", error), "-"
    except ValueError:  # malformed URL
        return False, "invalid URL", "-"


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CONFIG
    targets = load_targets(path)
    if not targets:
        sys.exit("Error: no services in the config file")

    failures = 0
    for target in targets:
        name = target.get("name", "unnamed")
        ok, status, latency = check_service(target.get("url", ""))
        print(f"[{'ONLINE' if ok else 'FAILED'}] {name:<18} {status} {latency}")
        failures += not ok

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
