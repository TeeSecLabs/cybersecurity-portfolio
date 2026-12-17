#!/usr/bin/env python3
"""TeeSecLabs: local SOC authentication event triage (synthetic data only)."""
import argparse
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path


def load_events(path):
    events = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                e = json.loads(line)
                if not isinstance(e, dict):
                    raise ValueError("event must be an object")
                for key in ("timestamp", "event_id", "source_ip", "account", "result"):
                    if not isinstance(e.get(key), str) or not e[key].strip():
                        raise ValueError(f"invalid {key}")
                stamp = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00"))
                if stamp.tzinfo is None:
                    raise ValueError("timestamp must include timezone")
                if e["result"] not in {"failure", "success"}:
                    raise ValueError("unsupported result")
                events.append((stamp, line_no, e))
            except (ValueError, TypeError) as exc:
                raise ValueError(f"line {line_no}: {exc}") from exc
    ids = [e["event_id"] for _, _, e in events]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate event_id")
    return sorted(events)


def detect(events, threshold=3, window_minutes=5):
    """Emit one alert per failure burst; flag successes with recent same-source failures."""
    if threshold < 1 or window_minutes < 1:
        raise ValueError("threshold and window must be positive")
    window = timedelta(minutes=window_minutes)
    history = defaultdict(deque)
    alerted = set()
    results = []
    for stamp, _, event in events:
        source = event["source_ip"]
        q = history[source]
        while q and stamp - q[0][0] > window:
            q.popleft()
        if len(q) < threshold:
            alerted.discard(source)
        if event["result"] == "failure":
            q.append((stamp, event))
            if len(q) >= threshold and source not in alerted:
                alerted.add(source)
                results.append({
                    "rule": "repeated_auth_failures",
                    "priority": "medium",
                    "timestamp": event["timestamp"],
                    "source_ip": source,
                    "failure_count": len(q),
                    "accounts": sorted({item["account"] for _, item in q}),
                    "evidence_ids": [item["event_id"] for _, item in q],
                })
        elif len(q) >= threshold:
            results.append({
                "rule": "success_after_failure_burst",
                "priority": "high",
                "timestamp": event["timestamp"],
                "source_ip": source,
                "success_account": event["account"],
                "same_account_in_failures": any(
                    item["account"] == event["account"] for _, item in q
                ),
                "evidence_ids": [item["event_id"] for _, item in q] + [event["event_id"]],
            })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path)
    parser.add_argument("--threshold", type=int, default=3)
    parser.add_argument("--window-minutes", type=int, default=5)
    args = parser.parse_args()
    try:
        events = load_events(args.events)
        alerts = detect(events, args.threshold, args.window_minutes)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps({"events_processed": len(events), "alerts": alerts}, indent=2))


if __name__ == "__main__":
    main()
