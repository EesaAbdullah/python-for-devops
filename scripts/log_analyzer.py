"""
log_analyzer.py
Counts ERROR messages in a log file.
"""

import argparse

# Setup argument parser
parser = argparse.ArgumentParser(description="Analyze log files")
parser.add_argument(
    "--file",
    required=True,
    help="Path to log file"
)

args = parser.parse_args()

error_count = 0

# Read log file line by line
with open(args.file, "r") as log:
    for line in log:
        if "ERROR" in line:
            error_count += 1

print(f"Log file: {args.file}")
print(f"Total ERROR entries: {error_count}")


# To run the script, use the command:
# python log_analyzer.py --file sample.log
# Make sure to replace sample.log with the actual log file path you want to analyze.