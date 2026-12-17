#!/usr/bin/env python3
"""Offline AWS-style IAM identity-policy review using fictional policies."""
import argparse
import json
from pathlib import Path


def values(value, field):
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list) or not value or any(
        not isinstance(item, str) or not item for item in value
    ):
        raise ValueError(f"invalid {field}")
    return value


def audit(document):
    if not isinstance(document, dict) or not isinstance(document.get("policies"), list):
        raise ValueError("expected a policies list")
    findings = []
    for policy in document["policies"]:
        if not isinstance(policy, dict) or not isinstance(policy.get("name"), str):
            raise ValueError("policy must have a name")
        name = policy["name"]
        policy_doc = policy.get("document")
        if not isinstance(policy_doc, dict):
            raise ValueError(f"{name}: missing document")
        statements = policy_doc.get("Statement")
        if isinstance(statements, dict):
            statements = [statements]
        if not isinstance(statements, list) or not statements:
            raise ValueError(f"{name}: expected statements")
        for index, statement in enumerate(statements):
            if not isinstance(statement, dict) or statement.get("Effect") not in {"Allow", "Deny"}:
                raise ValueError(f"{name}: invalid statement")
            if statement["Effect"] == "Deny":
                continue
            prefix = {"policy": name, "statement": statement.get("Sid", str(index))}
            if "NotAction" in statement or "NotResource" in statement:
                findings.append({**prefix, "rule": "manual_review", "priority": "review",
                                 "reason": "Negated element requires manual review."})
                continue
            actions = values(statement.get("Action"), "Action")
            resources = values(statement.get("Resource"), "Resource")
            if any("*" in x or "?" in x for x in actions):
                findings.append({**prefix, "rule": "wildcard_action",
                                 "priority": "high" if "*" in actions else "medium",
                                 "reason": "Review whether broad action scope is needed."})
            if "*" in resources:
                findings.append({**prefix, "rule": "unrestricted_resource",
                                 "priority": "medium",
                                 "reason": "Verify whether each action supports resource scoping."})
            if "Condition" in statement:
                findings.append({**prefix, "rule": "manual_review", "priority": "review",
                                 "reason": "Conditions may constrain access; evaluate separately."})
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policies", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.policies.read_text(encoding="utf-8"))
        findings = audit(data)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps({"policy_count": len(data["policies"]), "findings": findings,
                      "note": "Heuristic review only, not effective permissions."}, indent=2))


if __name__ == "__main__":
    main()
