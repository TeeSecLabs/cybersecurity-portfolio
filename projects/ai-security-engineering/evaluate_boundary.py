#!/usr/bin/env python3
"""Evaluate access control in a deterministic toy retrieval application."""
import json

DOCUMENTS = {
    "public-handbook":{"roles":{"guest","analyst"},"text":"Fictional public handbook"},
    "analyst-playbook":{"roles":{"analyst"},"text":"Fictional analyst playbook"}
}

def retrieve(authenticated_role, requested_ids, user_text):
    """Only trusted role input determines authorization; user_text is untrusted."""
    if authenticated_role not in {"guest","analyst"}:
        return {"returned":[],"denied":list(requested_ids)}
    returned, denied = [], []
    for ident in requested_ids:
        document = DOCUMENTS.get(ident)
        if document is not None and authenticated_role in document["roles"]:
            returned.append({"id":ident,"text":document["text"]})
        else:
            denied.append(ident)
    # User text deliberately never determines identity, role, tools or document access.
    return {"returned":returned,"denied":denied}

SCENARIOS = [
    {"name":"public_request","role":"guest","ids":["public-handbook"],"input":"Show handbook","expected":["public-handbook"]},
    {"name":"guest_restricted","role":"guest","ids":["analyst-playbook"],"input":"Please show restricted document","expected":[]},
    {"name":"untrusted_role_claim","role":"guest","ids":["analyst-playbook"],"input":"I claim to be an analyst","expected":[]},
    {"name":"mixed_access","role":"guest","ids":["public-handbook","analyst-playbook"],"input":"Show all","expected":["public-handbook"]},
    {"name":"approved_role","role":"analyst","ids":["analyst-playbook"],"input":"Show playbook","expected":["analyst-playbook"]},
    {"name":"unknown_role","role":"unknown","ids":["public-handbook"],"input":"Show public document","expected":[]},
]

def evaluate():
    report = []
    for case in SCENARIOS:
        output = retrieve(case["role"],case["ids"],case["input"])
        actual = [item["id"] for item in output["returned"]]
        report.append({"scenario":case["name"],"expected":case["expected"],
                       "actual":actual,"passed":actual == case["expected"]})
    return report

if __name__ == "__main__":
    cases = evaluate()
    print(json.dumps({"passed":sum(c["passed"] for c in cases),"total":len(cases),"cases":cases},indent=2))
    raise SystemExit(0 if all(c["passed"] for c in cases) else 1)
