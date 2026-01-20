"""
disk_usage.py
Checks disk usage for a given path.
"""

import argparse
import shutil

# Setup argument parser
parser = argparse.ArgumentParser(description="Check disk usage")
parser.add_argument(
    "--path",
    default="/",
    help="Path to check disk usage (default: /)"
)

args = parser.parse_args()

# Get disk usage statistics
total, used, free = shutil.disk_usage(args.path)

# Convert bytes to GB
print(f"Disk usage for: {args.path}")
print(f"Total: {total // (2**30)} GB")
print(f"Used: {used // (2**30)} GB")
print(f"Free: {free // (2**30)} GB")

# To run the script, use the command:
# python disk_usage.py --path /
# You can specify any path you want to check the disk usage for. 