#!/usr/bin/env python3
"""Evaluate a fictional Linux configuration against a stated training baseline."""
import argparse
import json
from pathlib import Path

BEFORE = {"root_ssh_login": True, "password_ssh": True, "key_access_verified": False,
          "firewall_active": False, "pending_security_updates": 4,
          "listening_services": ["ssh", "http", "test-debug"]}
AFTER = {"root_ssh_login": False, "password_ssh": False, "key_access_verified": True,
         "firewall_active": True, "pending_security_updates": 0,
         "listening_services": ["ssh", "http"]}
APPROVED_SERVICES = {"ssh", "http"}

def audit(snapshot):
    required = {"root_ssh_login", "password_ssh", "key_access_verified", "firewall_active",
                "pending_security_updates", "listening_services"}
    if not isinstance(snapshot, dict) or not required <= snapshot.keys():
        raise ValueError("incomplete baseline snapshot")
    for key in ("root_ssh_login", "password_ssh", "key_access_verified", "firewall_active"):
        if type(snapshot[key]) is not bool:
            raise ValueError(f"{key} must be boolean")
    count = snapshot["pending_security_updates"]
    if type(count) is not int or count < 0:
        raise ValueError("invalid update count")
    services = snapshot["listening_services"]
    if not isinstance(services, list) or not all(isinstance(s, str) for s in services):
        raise ValueError("invalid service list")
    checks = [
        ("root_ssh_disabled", not snapshot["root_ssh_login"], "Review direct root SSH access."),
        ("key_access_verified", snapshot["key_access_verified"], "Verify approved alternative access before any authentication change."),
        ("password_ssh_disabled", not snapshot["password_ssh"], "Review password login only after approved key/recovery access is verified."),
        ("firewall_active", snapshot["firewall_active"], "Review host firewall against the lab policy."),
        ("security_updates_current", count == 0, "Review updates in an authorized maintenance window."),
        ("approved_services_only", not (set(services) - APPROVED_SERVICES), "Investigate services outside the lab allowlist."),
    ]
    return [{"check": name, "passed": passed, "review": note} for name, passed, note in checks]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Local JSON file; omit for synthetic before/after demo")
    args = parser.parse_args()
    try:
        data = {"snapshot": audit(json.loads(args.snapshot.read_text()))} if args.snapshot else {
            "before": audit(BEFORE), "after": audit(AFTER)}
    except (ValueError, OSError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()
