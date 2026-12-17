# Linux Hardening Lab — Baseline Configuration Review

**Status:** Runnable AI-assisted starter lab. Code and sample results have been evaluated locally; personal walkthrough and independent analysis remain pending.

## Run locally

Requires Python 3.9+; uses only the standard library. From this project directory:

```sh
python3 audit_baseline.py
python3 -m unittest -v test_lab.py
```

## What this demonstrates

A read-only baseline checker evaluates a fictional before/after Linux snapshot against six explicit training controls: direct root SSH, alternative access verification, password authentication, firewall state, pending security updates and an approved service list. It does not read or change a real host.

## Expected result

The before fixture has six review findings; the after fixture passes all six checks. These are synthetic facts, not measurements taken from a Linux VM.

## Learner exercises

- Compare the evidence before and after, and explain why each control matters.
- Define an approved service list for a fictional workload and adjust a copy of the fixture.
- Write a change plan with rollback, recovery access, authorized maintenance and verification steps.
- If you later use an isolated VM, record its actual settings and build your own evidence. Never change SSH authentication without verified alternative access and a recovery path.

## Limitations

This is a narrow training policy rather than a comprehensive Linux hardening benchmark. It does not measure effective firewall rules, package advisories or SSH configuration precedence. No real operating system was modified.

## Portfolio integrity

The initial code and fixtures were generated with AI assistance. All data is fictional. Record your own execution, findings and modifications before presenting this as independently completed work.
