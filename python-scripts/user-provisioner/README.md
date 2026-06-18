# Local User Provisioning & Account Security Audit

A streamlined Python systems utility that reads requested account names from a flat-file matrix, audits them against active Unix passwd records, and generates cryptographically secure temporary staging credentials.

This tool functions as an identity safety layer for systems administrators onboarding batches of users, preventing profile overwrites and enforcing modern password complexity baselines.

## Features

* **Passive Passwd Resolution:** Safely parses the standard system account file (`/etc/passwd`) via native stream loops to index active system allocations.
* **Cryptographic Staging Protection:** Deploys the Python `secrets` algorithm engine to create high-entropy, randomized 14-character temporary validation keys.
* **String Compliance Scanners:** Sanitizes raw incoming string requests, rejecting characters that violate standard POSIX login string rules.
* **Multi-State Operational Awareness:** Automatically identifies execution privilege tiers, dropping into a read-only reporting mode if executed without administrative access (`UID != 0`).

## Code Blueprint & Concepts Proved

Writing this tool required handling core Python and systems engineering concepts:
* **Flat-File Database Extraction:** Slicing structural delimiters (colon-separated arrays) within Unix system matrices without pulling external dependencies.
* **Secure Entropy Mapping:** Enforcing true mathematical randomness via `secrets.choice` to mitigate cryptographic timing exploits common in consumer pseudo-random engines.
* **Operational Mode Shifting:** Interrogating runtime variables via `os.getuid()` to dynamically pivot tool capabilities based on environment constraints.

## Usage

### Prerequisites
The script operates on any POSIX-compliant platform running Python 3 and requires no third-party module environments.

### 1. Execute Staging Routine
Initialize the tool dependencies locally:
    python3 user_provisioner.py