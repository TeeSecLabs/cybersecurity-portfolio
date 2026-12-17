# Cloud Security Lab — IAM Least-Privilege Review

**Status:** Runnable offline AWS-style policy review starter; personal lab exercises pending. Nothing is deployed to AWS and no cloud account or billing information is needed.

## Objective

Practice identity and access management review by reading example JSON policy statements, flagging broad permissions and proposing a narrower policy for a fictional report reader.

```mermaid
flowchart LR
  A[Fictional IAM policies] --> B[Local JSON review]
  B --> C[Scope and wildcard checks]
  C --> D[Findings and remediation proposal]
  D --> E[Manual validation]
```

## Run locally (Python 3.9+; standard library only)

```sh
python3 audit_policies.py sample_policies.json
python3 -m unittest -v test_audit_policies.py
```

## Expected findings

| Example | Result |
| --- | --- |
| demo-overbroad | Wildcard action and unrestricted resource warnings |
| demo-service-wildcard | Wildcard action warning |
| demo-scoped-read | No warning by these limited rules |
| demo-deny | No Allow-scope warning |

The expected output is three findings from four policies. No finding does **not** mean a policy is safe. Explicit Deny, resource policies, conditions, service-specific authorization and other policy layers require separate analysis.

## Learner exercises

- Compare the broad and scoped examples; explain why a fictional report reader does not need administrative access.
- Modify the sample broad statement to grant only the documented report-reading capability. Run the audit again.
- Explain why the exact resource scope and actions must match the application's requirements.
- Add a fictional condition and explain why the review intentionally does not evaluate its effect.
- Record the original findings, the proposed change, and expected access tests in a short report. Do not claim access tests were performed unless they were.

## Next stage: authorized sandbox (not deployed)

Use an isolated cloud sandbox only after understanding its cost controls and permissions. Validate the intended access and denial cases with the service's policy evaluation tools, capture evidence, and remove the unused resources. Do not use real credentials, customer data, production roles, or deploy the broad example policies. This project does not provision anything.

## Limitations

This simple static reviewer is not an AWS policy engine, compliance certification, or effective-permissions analyzer. It reports review signals; it does not calculate grants or prove that a resource is public. Some services need broad resource scopes, and conditions may narrow an Allow. All examples are fictional and intentionally simplified. The code and samples are AI-assisted; learner execution and analysis have not yet been completed.
