"""
service_checker.py
Checks whether a Linux service is running.
"""

import argparse
import subprocess

# Setup argument parser
parser = argparse.ArgumentParser(description="Check service status")
parser.add_argument(
    "--service",
    required=True,
    help="Service name (example: nginx)"
)

args = parser.parse_args()

# Run systemctl command
result = subprocess.run(
    ["systemctl", "is-active", args.service],
    capture_output=True,
    text=True
)

# Check service status
if result.stdout.strip() == "active":
    print(f"Service '{args.service}' is running")
else:
    print(f"Service '{args.service}' is NOT running")

# To run the script, use the command:
# python service_checker.py --service nginx
# Make sure to replace nginx with any  service name you want to check.