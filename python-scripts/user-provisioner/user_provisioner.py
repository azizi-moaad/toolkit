#!/usr/bin/env python3
"""
System User Provisioning and Security Audit Utility.
Safely checks local system accounts and generates secure staging configurations.
"""

import os
import sys
import secrets
import string

USER_LIST_FILE = "new_users.txt"
PASSWORD_LENGTH = 14

def get_existing_users():
    """Parses /etc/passwd to get a set of all existing system usernames."""
    existing_users = set()
    try:
        with open("/etc/passwd", "r") as f:
            for line in f:
                # /etc/passwd fields are colon-separated; index 0 is the username
                if line.strip() and not line.startswith("#"):
                    parts = line.split(":")
                    if parts:
                        existing_users.add(parts[0])
    except IOError as e:
        print(f"Error: Unable to read /etc/passwd: {e}", file=sys.stderr)
        sys.exit(1)
    return existing_users

def generate_secure_password(length=14):
    """Generates a highly secure random string for temporary account staging."""
    # Combines letters, digits, and safe punctuation marks
    alphabet = string.ascii_letters + string.digits + "!@#$^*()-_=+"
    return "".join(secrets.choice(alphabet) for _ in range(length))

def main():
    print("--- SYSTEM ACCOUNT AUDIT & PROVISIONING TOOL ---")
    
    # 1. Enforce root/sudo check since reading /etc/passwd or provisioning requires privileges
    if os.getuid() != 0:
        print("Warning: Running without root privileges. Audit mode only.", file=sys.stderr)
        print("-----------------------------------------------------------\n")

    # 2. Check for the input file template
    if not os.path.exists(USER_LIST_FILE):
        with open(USER_LIST_FILE, "w") as f:
            f.write("# Add one username per line\njdoe\nsmith_b\n")
        print(f"[!] Target list '{USER_LIST_FILE}' not found. Created a template file.")
        print("[!] Please populate it with desired usernames and re-run.\n")
        sys.exit(0)

    # 3. Read raw users from input file
    with open(USER_LIST_FILE, "r") as f:
        requested_users = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    if not requested_users:
        print("No valid target accounts parsed from input file.")
        sys.exit(0)

    # 4. Audit against current active system accounts
    system_accounts = get_existing_users()
    print(f"[*] Auditing {len(requested_users)} requested accounts against local environment...")
    print("-----------------------------------------------------------")

    for username in requested_users:
        # Validate username format basics (no spaces or weird symbols)
        if not username.isalnum() and "_" not in username and "-" not in username:
            print(f"  [REJECTED] '{username}' contains illegal special characters.")
            continue

        if username in system_accounts:
            print(f"  [CONFLICT] User '{username}' already exists on this system.")
        else:
            # Generate temporary secure credentials
            temp_pass = generate_secure_password(PASSWORD_LENGTH)
            print(f"  [STAGED]   User '{username}' is clear. Temp Password: {temp_pass}")

    print("\n--- PROVISIONING AUDIT COMPLETE ---")

if __name__ == "__main__":
    main()