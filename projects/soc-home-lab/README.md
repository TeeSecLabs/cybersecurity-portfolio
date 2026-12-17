# SOC Home Lab — Authentication Detection and Incident Triage

**Status:** Runnable AI-assisted starter project; personal lab exercises pending. No live SIEM or VM has been deployed.

## Goal

Practice the fundamental SOC workflow: ingest telemetry, normalize timestamps, correlate events in a sliding time window, produce evidence-backed alerts and triage.

```mermaid
flowchart LR
  A[Synthetic JSONL telemetry] --> B[Validation and time sorting]
  B --> C[5-minute correlation engine]
  C --> D[JSON alerts with event IDs]
  D --> E[Analyst investigation]
```

## Run locally (Python 3.9+; no external dependencies)

```sh
python3 soc_triage.py sample_events.jsonl
python3 -m unittest -v test_soc_triage.py
python3 soc_triage.py sample_events.jsonl --threshold 4
```

## Detection rules and expected results

| Rule | Logic | Expected evidence |
| --- | --- | --- |
| Repeated failures | At least 3 failures per source IP within 5 minutes | E01, E02, E03; medium triage priority |
| Success after failure burst | A success from the same source while >=3 recent failures remain | E01–E04; high triage priority |
| Negative control | Failures separated by more than 5 minutes | No alert for 198.51.100.20 |

Nine synthetic events should produce two alerts. A threshold of four should produce zero. Priority here is a lab convention, not confirmation of compromise. Shared source IPs and normal password mistakes can cause false positives.

## Analyst exercise

1. Run the detector and save the JSON report locally.
2. Trace each alert back to the input IDs. Record the accounts, time window and reason for escalation.
3. Compare the higher threshold and explain tradeoffs for false positives.
4. Investigate what additional evidence would be needed: account owner confirmation, device identity, MFA results, other sign-in context.
5. In a fictional incident, recommend escalation to the responsible owner, account containment if validated, and evidence retention according to policy.

## Next stage: live lab (not yet deployed)

Use an isolated lab machine or sandbox, install a SIEM separately, ingest only guest VM authentication events, reproduce the two rules, and record screenshots and a test report. This repository does not connect to or monitor live systems.

## Limitations and ethics

The detector only handles the supplied authentication schema. It does not identify malicious intent, validate IP ownership, or perform automated containment. The sample uses documentation-only IP ranges and fictional accounts; never commit real authentication logs or personal details. The code and initial datasets are AI-assisted. Document your own execution, analysis and improvements before presenting the project as independently completed.
