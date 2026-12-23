#!/usr/bin/env python3
"""Create Linux accounts from a list, with temporary passwords.

Usage: user_provisioner.py [users.txt] [--apply]
Without --apply it only reports what it would do.
"""
import argparse
import os
import pwd
import re
import secrets
import string
import subprocess
import sys
from pathlib import Path

# lowercase letter or _ first, then lowercase, digits, _ or -, 32 characters at most
USERNAME = re.compile(r"[a-z_][a-z0-9_-]{0,31}")
ALPHABET = string.ascii_letters + string.digits + "!@#$^*()-_=+"


def exists(username):
    try:
        pwd.getpwnam(username)
        return True
    except KeyError:
        return False


def create_user(username):
    password = "".join(secrets.choice(ALPHABET) for _ in range(14))
    subprocess.run(["useradd", "--create-home", username], check=True)
    # Sent through stdin so the password never appears in the process list
    subprocess.run(["chpasswd"], input=f"{username}:{password}\n", text=True, check=True)
    subprocess.run(["chage", "--lastday", "0", username], check=True)  # change at first login
    return password


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="new_users.txt")
    parser.add_argument("--apply", action="store_true", help="create the accounts")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists():
        sys.exit(f"Error: {path} not found. Put one username per line in it.")
    if args.apply and os.geteuid() != 0:
        sys.exit("Error: --apply needs root.")

    lines = (line.strip() for line in path.read_text().splitlines())
    failed = 0
    for name in (n for n in lines if n and not n.startswith("#")):
        if not USERNAME.fullmatch(name):
            print(f"[REJECTED] {name!r}: invalid username")
        elif exists(name):
            print(f"[EXISTS]   {name}")
        elif not args.apply:
            print(f"[WOULD ADD] {name}")
        else:
            try:
                print(f"[CREATED]  {name}  temporary password: {create_user(name)}")
            except subprocess.CalledProcessError as error:
                print(f"[FAILED]   {name}: {error}", file=sys.stderr)
                failed += 1

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
