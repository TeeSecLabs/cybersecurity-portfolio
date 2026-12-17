# Network Traffic Analysis — Offline Flow Triage

**Status:** Runnable AI-assisted starter lab. Code and sample results have been evaluated locally; personal walkthrough and independent analysis remain pending.

## Run locally

Requires Python 3.9+; uses only the standard library. From this project directory:

```sh
python3 analyze_flows.py
python3 -m unittest -v test_lab.py
```

## What this demonstrates

A small offline analyzer classifies synthetic flow records with source, destination, destination port, transport protocol and transferred byte count. It flags traffic leaving the defined lab subnet on a port outside the fictional allowlist or above the configured volume threshold.

## Expected result

Four sample flows yield two findings: F2 uses an unexpected outbound port and F3 exceeds the one-million-byte threshold. An internal flow with the same volume is not flagged under this particular rule. The addresses outside the lab subnet are documentation examples, not actual internet hosts.

## Learner exercises

- Explain the difference between a packet, a connection and a summarized flow.
- Adjust the allowlist or volume threshold and compare false positives.
- Write a triage note identifying what evidence would establish an unusual transfer.
- Later, in an isolated authorized sandbox, compare the flow summary with a packet capture you generate yourself. Record the capture filter and observations; do not upload real traffic.

## Limitations

This does not capture packets, decode payloads, scan networks or prove malicious traffic. The local subnet and port/volume rules are intentionally simplified; legitimate traffic may trigger them. No real network traffic is generated or collected.

## Portfolio integrity

The initial code and fixtures were generated with AI assistance. All data is fictional. Record your own execution, findings and modifications before presenting this as independently completed work.
