# Storage Triage & Volatile Cache Purge Utility

A automated Python systems utility designed to evaluate root partition storage capacities and execute safe, low-level volatile file purging when disk saturation risks are identified.

This utility operates natively as a background system cron job or standalone administrative diagnostic daemon within Linux environments.

## Features

* **High-Performance Stream Scanning:** Deploys kernel-optimized directory stream indexing (`os.scandir`) to evaluate cache spaces rapidly without loading massive directory structures into volatile RAM.
* **Proactive Threshold Enforcement:** Continuously monitors native partition blocks, initializing automated file clearances the moment storage metrics cross a configurable safety ceiling (default 80%).
* **Destructive Scope Boundaries:** Enforces rigid safety filters to isolate and target raw terminal leaf files while preserving base structural directories and critical mounting paths.
* **Privilege State Validation:** Actively interrogates active system states (`os.getuid()`), halting execution immediately if called by unprivileged users to prevent fragmented runtime permission blocks.

## Code Blueprint & Concepts Proved

Writing this tool required handling core Python and systems engineering concepts:
* **System Resource Evaluation:** Harnessing native `shutil.disk_usage` hooks to probe partition sectors directly for sector allocation data.
* **High-Volume Directory Traversal:** Utilizing descriptor-driven loop structures to bypass the severe execution lags typical of string-array manipulation modules like `os.listdir`.
* **Substream Logging Integration:** Hooking directly into Python’s `logging` runtime framework to properly classify system states into production-grade informational logs and critical alerts.

## Usage

### Prerequisites
The script operates out-of-the-box on any modern Linux distribution using a standard Python 3 runtime environment. Root/sudo access is required to purge system files owned by alternative daemon accounts.

### 1. Set Executable Bits
Grant the utility standard script execution rights:
    chmod +x disk_cleanup.py