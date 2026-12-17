# Incident Response Case Study — Suspicious Sign-in Activity

**Status:** AI-assisted simulated case study and investigator worksheet. Based only on fictional data from the [SOC home lab](../soc-home-lab/README.md); no real incident or containment was performed.

## Executive summary

The sample SOC detector identifies three failed authentications from a single documentation-range source within two minutes, followed by a successful authentication. This is a reasonable escalation candidate, but it does not establish unauthorized access. Additional identity and device evidence is needed.

## Evidence and timeline (UTC)

| Event ID | Time | Observed event |
| --- | --- | --- |
| E01 | 08:00 | Failed sign-in for demo_alex |
| E02 | 08:01 | Failed sign-in for demo_jamie |
| E03 | 08:02 | Failed sign-in for demo_alex |
| E04 | 08:03 | Successful sign-in for demo_alex |

The four events share source 192.0.2.10. The sample detector emits a repeated-failures alert and a success-after-failure-burst alert.

## Working hypotheses

- A genuine user could have mistyped a password and later signed in successfully.
- A shared source could represent unrelated devices or accounts.
- An unauthorized authentication attempt may have succeeded; this is not established by the available dataset.

## Triage and response proposal

| Step | Proposed activity | Evidence needed |
| --- | --- | --- |
| Validate | Confirm the log schema, time window and event IDs | Authentication records |
| Scope | Determine whether other accounts or devices are affected | Additional sign-in history |
| Confirm | Contact the account owner via verified channels and review MFA and device information | Owner response, MFA and device records |
| Contain if justified | Escalate to the authorized identity/security administrator for policy-approved containment | Verified suspicious activity and authorization |
| Recover and learn | Verify normal access, review detection tuning and close according to policy | Recovery and review records |

**Disposition:** Needs investigation. No compromise confirmed, no live actions taken.

## Learner worksheet

After running the SOC lab, independently complete:

- Alert ID / date:
- Affected fictional accounts:
- Evidence supporting escalation:
- Evidence against escalation:
- Alternative explanation:
- Requested additional evidence:
- Recommended next action and rationale:
- Detection improvements:

Use only fictional or authorized lab records. This document is a practice report, not professional incident experience.
