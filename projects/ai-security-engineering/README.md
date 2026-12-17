# AI Security Engineering — Authorization Boundary Evaluation

**Status:** Runnable AI-assisted starter lab. Code and sample results have been evaluated locally; personal walkthrough and independent analysis remain pending.

## Run locally

Requires Python 3.9+; uses only the standard library. From this project directory:

```sh
python3 evaluate_boundary.py
python3 -m unittest -v test_lab.py
```

## What this demonstrates

A toy retrieval pipeline enforces access policy before returning fictional documents to a hypothetical AI application. The access decision uses a role supplied by a trusted caller, never a role claim in untrusted user text.

```mermaid
flowchart LR
  A[Trusted authenticated role] --> C[Authorization gate]
  B[Untrusted text and requested document IDs] --> C
  C --> D[Only authorized documents]
  D --> E[Hypothetical AI context]
```

## Threat model

The assets are restricted document contents. The trust boundary is between an authenticated identity and untrusted input. The toy control prevents unauthorized retrieval at this boundary; unauthorized user text alone cannot grant a role.

## Expected result

Six synthetic evaluation cases pass: allowed public lookup, restricted guest lookup, an untrusted role claim, mixed-access retrieval, analyst access and denial for an unknown role.

## Learner exercises

- Explain why access decisions belong outside an AI model.
- Add a fictional document restricted to a third role; add positive and negative tests.
- Document other risks in a real retrieval application: identity verification, logging, stale permissions, side channels, untrusted retrieved content, and tool permissions.
- Produce an evaluation report with intended security properties, test cases, pass/fail results and limitations.

## Limitations

There is no live language model, external API, authenticated session, secret, or real datastore. The role is trusted by assumption and the test does not prove robustness against prompt injection or model behavior. It illustrates a security boundary only. In a real application, authorization must be tied to verified identities and enforced on every relevant operation.

## Portfolio integrity

The initial code and fixtures were generated with AI assistance. All data is fictional. Record your own execution, findings and modifications before presenting this as independently completed work.
