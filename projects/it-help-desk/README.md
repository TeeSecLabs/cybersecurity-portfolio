# IT Help Desk Lab — Ticket Triage and Troubleshooting

**Status:** Runnable AI-assisted starter lab. Code and sample results have been evaluated locally; personal walkthrough and independent analysis remain pending.

## Run locally

Requires Python 3.9+; uses only the standard library. From this project directory:

```sh
python3 triage_tickets.py
python3 -m unittest -v test_lab.py
```

## What this demonstrates

A rules-based service desk classifier routes five fictional tickets based on affected scope, whether work is blocked, and a possible security signal. It suggests non-destructive troubleshooting checks and escalation.

## Expected results

| Ticket | Scenario | Lab priority |
| --- | --- | --- |
| HD101 | Organization-wide network outage | P1 |
| HD102 | Individual sign-in blocked | P2 |
| HD103 | Individual printer issue, not blocking work | P3 |
| HD104 | Possible account security concern | Security review |
| HD105 | Team software issue, work not blocked | P3 |

These priorities are an example lab convention, not any employer's SLA.

## Learner exercises

- For each ticket, write a professional acknowledgment, clarifying question and troubleshooting plan.
- Explain which evidence would warrant escalation, and how to verify a resolution.
- Draft a knowledge-base article using a fictional printer fault or login problem.
- Complete a practice ticket with environment, error, impact, actions taken, result and next step. Never include passwords, codes or personal customer information.

## Limitations

The classifier does not remotely access devices, open actual tickets, change user accounts, or determine real security severity. Real support workflows must follow employer authorization, policies and escalation rules.

## Portfolio integrity

The initial code and fixtures were generated with AI assistance. All data is fictional. Record your own execution, findings and modifications before presenting this as independently completed work.
