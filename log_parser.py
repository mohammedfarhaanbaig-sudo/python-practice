"""Basic Python practice: reading a log file and counting error lines.

Usage: python3 log_parser.py <logfile>
"""

import sys
from collections import Counter


def parse_log(path):
    levels = Counter()
    errors = []
    with open(path) as f:
        for line in f:
            for level in ("ERROR", "WARN", "INFO"):
                if level in line:
                    levels[level] += 1
                    if level == "ERROR":
                        errors.append(line.strip())
                    break
    return levels, errors


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 log_parser.py <logfile>")
        sys.exit(1)
    counts, error_lines = parse_log(sys.argv[1])
    print("Counts:", dict(counts))
    print("Error lines:")
    for line in error_lines:
        print(" ", line)
