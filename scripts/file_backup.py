"""
file_backup.py
Creates a timestamped ZIP backup of a directory.
"""

import argparse
import shutil
from datetime import datetime

# Setup argument parser
parser = argparse.ArgumentParser(description="Backup a directory")
parser.add_argument(
    "--source",
    required=True,
    help="Directory to back up"
)
parser.add_argument(
    "--destination",
    default="backups",
    help="Backup destination directory"
)

args = parser.parse_args()

# Create timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_name = f"{args.destination}/backup_{timestamp}"

# Create ZIP archive
shutil.make_archive(backup_name, 'zip', args.source)

print(f"Backup created: {backup_name}.zip")



# To run the script, use the command:
# python file_backup.py --source /path/to/directory --destination /path/to/backup
# Make sure to replace /path/to/directory and /path/to/backup with actual paths.