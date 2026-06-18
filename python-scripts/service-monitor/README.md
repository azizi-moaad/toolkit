# Service Availability & API Endpoint Monitor

A zero-dependency Python utility designed to audit web service availability, verify HTTP status responses, and measure endpoint latency.

This tool functions as a headless probe to monitor local or remote web infrastructure, exiting with conditional system codes compatible with standard monitoring agents and cron automation.

## Features

* **JSON Configuration Layout:** Decouples execution logic from target data by externalizing endpoints into an editable JSON matrix.
* **Granular Network Exception Mapping:** Differentiates between server-side HTTP faults (4xx/5xx status) and low-level transport network dropouts (DNS or connection timeouts).
* **Automated Latency Benchmarking:** Tracks exact endpoint round-trip response times measured in milliseconds.
* **Automation-Ready Exits:** Passes structural exit signals (`sys.exit(1)`) directly back to the system shell upon detecting core infrastructure status failures.

## Code Blueprint & Concepts Proved

Writing this tool required handling core Python and systems engineering concepts:
* **Standard Library Sufficiency:** Utilizing native `urllib.request` network binaries to achieve zero external dependencies, removing the overhead of package environments (`pip`/`virtualenv`).
* **Matrix Exception Tracking:** Isolating precise error boundaries using layered `try/except` constructs (`HTTPError` vs. `URLError`).
* **Volatile Output Alignment:** Implementing dynamic text matrix spacing formatting (`{name:<18}`) to maintain clean terminal readable layout outputs without adding third-party table layout layers.

## Usage

### Prerequisites
The utility runs on any modern Python 3 interpreter environment and requires no additional package installations.

### 1. Execute Script
Run the script to initialize the baseline parameters:
    python3 service_monitor.py