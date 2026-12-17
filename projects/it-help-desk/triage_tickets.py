#!/usr/bin/env python3
"""Classify fictional IT support tickets and propose non-destructive checks."""
import json

TICKETS = [
    {"id":"HD101","category":"network","scope":"organization","blocked":True,"security_signal":False},
    {"id":"HD102","category":"login","scope":"individual","blocked":True,"security_signal":False},
    {"id":"HD103","category":"printing","scope":"individual","blocked":False,"security_signal":False},
    {"id":"HD104","category":"login","scope":"individual","blocked":True,"security_signal":True},
    {"id":"HD105","category":"software","scope":"team","blocked":False,"security_signal":False},
]
CHECKS = {
    "network":["Confirm affected users and service status.","Record error and existing connection state.","Escalate widespread outage to network team."],
    "login":["Verify identity using approved process; never request passwords.","Record exact error.","Use approved recovery procedure or escalate."],
    "printing":["Confirm correct printer and queue.","Record status and error.","Check whether other users are affected."],
    "software":["Identify application, version and exact error.","Check approved known-issue documentation.","Escalate with reproduction details."],
}

def triage(ticket):
    if not isinstance(ticket,dict) or not isinstance(ticket.get("id"),str):
        raise ValueError("ticket must have an ID")
    if ticket.get("category") not in CHECKS or ticket.get("scope") not in {"individual","team","organization"}:
        raise ValueError("invalid category or scope")
    if type(ticket.get("blocked")) is not bool or type(ticket.get("security_signal")) is not bool:
        raise ValueError("invalid impact indicators")
    if ticket["security_signal"]:
        priority, route = "security-review", "security team"
        steps = ["Preserve ticket evidence; do not request passwords or codes.",
                 "Follow the approved security escalation path.",
                 "Avoid unapproved remediation; record actions and timestamps."]
    elif ticket["scope"] == "organization" and ticket["blocked"]:
        priority, route = "P1", "incident coordinator"
        steps = CHECKS[ticket["category"]]
    elif ticket["blocked"]:
        priority, route = "P2", "service desk"
        steps = CHECKS[ticket["category"]]
    else:
        priority, route = "P3", "service desk"
        steps = CHECKS[ticket["category"]]
    return {"id":ticket["id"],"priority":priority,"route":route,"initial_checks":steps}

if __name__ == "__main__":
    print(json.dumps([triage(t) for t in TICKETS],indent=2))
