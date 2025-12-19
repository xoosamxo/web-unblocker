#!/usr/bin/env python3
import os
import subprocess
import sys

SCRIPTS = [
    "src/google/google_unblocked.py",
    "src/amazon/amazon_unblocked.py",
]


def run(script_path, no_proxy=False):
    print(f"--- Running {script_path} ---")
    cmd = [sys.executable, script_path]
    if no_proxy:
        cmd.append("--no-proxy")
    subprocess.run(cmd, check=False)


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--no-proxy", action="store_true", help="Run examples without proxy (local dry-run)")
    args = parser.parse_args()

    if not args.no_proxy and not (os.environ.get("UNBLOCK_USER") and os.environ.get("UNBLOCK_PASS")):
        print("UNBLOCK_USER and UNBLOCK_PASS are not set. Export them and rerun this script, or use --no-proxy.")
        print("Example:")
        print("  export UNBLOCK_USER=USERNAME")
        print("  export UNBLOCK_PASS=PASSWORD")
        sys.exit(1)

    for s in SCRIPTS:
        run(s, no_proxy=args.no_proxy)


if __name__ == "__main__":
    main()
