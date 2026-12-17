#!/usr/bin/env python3
"""Summarize failed authentication attempts in a local synthetic CSV."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path


def analyze(path, threshold=3):
    """Flag sources with at least threshold failures across the supplied file."""
    if threshold < 1:
        raise ValueError("threshold must be positive")
    failures = Counter()
    users = defaultdict(set)
    with Path(path).open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        required = {"timestamp", "source_ip", "username", "result"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError("CSV must contain timestamp, source_ip, username, result")
        for number, row in enumerate(rows, 2):
            if any(not (row.get(key) or "").strip() for key in required):
                raise ValueError(f"Missing required value on line {number}")
            result = row["result"].strip().lower()
            if result not in {"success", "failure"}:
                raise ValueError(f"Unexpected result on line {number}")
            if result == "failure":
                source = row["source_ip"].strip()
                failures[source] += 1
                users[source].add(row["username"].strip())
    return [
        (source, count, sorted(users[source]))
        for source, count in sorted(failures.items(), key=lambda pair: (-pair[1], pair[0]))
        if count >= threshold
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--threshold", type=int, default=3)
    args = parser.parse_args()
    try:
        alerts = analyze(args.csv_file, args.threshold)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    if not alerts:
        print("No source met the failed-login threshold.")
    for source, count, names in alerts:
        print(f"{source}: {count} failures; accounts: {', '.join(names)}")
    print("Triage these results; repeated failures alone do not prove compromise.")


if __name__ == "__main__":
    main()
