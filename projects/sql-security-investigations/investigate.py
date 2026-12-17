#!/usr/bin/env python3
"""Analyze fictional security records in an in-memory SQLite database."""
import argparse
import json
import sqlite3

def build_database():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript("""
    CREATE TABLE accounts (username TEXT PRIMARY KEY, department TEXT NOT NULL);
    CREATE TABLE auth (event_id TEXT PRIMARY KEY, username TEXT NOT NULL,
        ts TEXT NOT NULL, source_ip TEXT NOT NULL, result TEXT NOT NULL);
    CREATE TABLE access_events (event_id TEXT PRIMARY KEY, username TEXT NOT NULL,
        ts TEXT NOT NULL, sensitivity TEXT NOT NULL);
    """)
    db.executemany("INSERT INTO accounts VALUES (?,?)", [
        ("demo_ava","finance"), ("demo_noah","support"), ("demo_jay","engineering")])
    db.executemany("INSERT INTO auth VALUES (?,?,?,?,?)", [
        ("A1","demo_ava","2026-12-01T08:00:00Z","192.0.2.10","failure"),
        ("A2","demo_ava","2026-12-01T08:01:00Z","192.0.2.10","failure"),
        ("A3","demo_ava","2026-12-01T08:02:00Z","192.0.2.10","failure"),
        ("A4","demo_ava","2026-12-01T08:03:00Z","192.0.2.10","success"),
        ("A5","demo_noah","2026-12-01T08:00:00Z","198.51.100.5","success"),
        ("A6","demo_jay","2026-12-01T08:04:00Z","203.0.113.8","failure")])
    db.executemany("INSERT INTO access_events VALUES (?,?,?,?)", [
        ("R1","demo_ava","2026-12-01T08:04:00Z","restricted"),
        ("R2","demo_noah","2026-12-01T08:05:00Z","standard")])
    return db

def run_queries(db, threshold=3, since="2026-12-01T00:00:00Z"):
    if threshold < 1:
        raise ValueError("threshold must be positive")
    repeated = db.execute("""
        SELECT a.username, u.department, a.source_ip, COUNT(*) AS failures
        FROM auth a JOIN accounts u ON a.username = u.username
        WHERE a.result = 'failure' AND a.ts >= ?
        GROUP BY a.username, u.department, a.source_ip
        HAVING COUNT(*) >= ? ORDER BY failures DESC, a.username, a.source_ip
        """, (since, threshold)).fetchall()
    timeline = db.execute("""
        SELECT event_id, username, ts, 'auth_' || result AS event
        FROM auth WHERE ts >= ?
        UNION ALL
        SELECT event_id, username, ts, 'access_' || sensitivity
        FROM access_events WHERE ts >= ?
        ORDER BY ts, event_id
        """, (since, since)).fetchall()
    return {"repeat_failure_groups": [dict(r) for r in repeated],
            "timeline": [dict(r) for r in timeline]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=int, default=3)
    args = parser.parse_args()
    db = build_database()
    try:
        print(json.dumps(run_queries(db, args.threshold), indent=2))
    except ValueError as exc:
        parser.exit(2, f"Error: {exc}\n")
    finally:
        db.close()

if __name__ == "__main__":
    main()
