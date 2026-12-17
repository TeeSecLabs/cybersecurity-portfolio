# Digital Forensics Lab — File Integrity Evidence

**Status:** Runnable AI-assisted starter lab. Code and sample results have been evaluated locally; personal walkthrough and independent analysis remain pending.

## Run locally

Requires Python 3.9+; uses only the standard library. From this project directory:

```sh
python3 verify_integrity.py
python3 -m unittest -v test_lab.py
```

## What this demonstrates

The Python tool reads evidence files in chunks and records their relative path, SHA-256 digest and byte size. It compares inventories to identify changed, missing, added and unchanged paths.

## Expected result

The default demo creates temporary fictional files, inventories them, modifies only those temporary files, and compares the results: one changed report, one missing note, one newly added file, and one unchanged reference. No user file is modified by the demo.

## Learner exercises

- Run the demo and explain what a changed digest indicates and what it cannot prove.
- Create your own fictional evidence folder, then run the read-only inventory command on it.
- Compare two copies of your fictional evidence; record tool version, time, collector and digest.
- Write a short practice chain-of-custody log with collection, transfer and verification fields.

## Limitations

This is file-integrity practice, not a forensic disk image, legal chain-of-custody system or malware analysis tool. Reads can affect metadata on some systems. It does not preserve filesystem timestamps or identify a person responsible for changes. Use synthetic or authorized lab evidence only; do not use it in place of professional forensic procedures.

## Portfolio integrity

The initial code and fixtures were generated with AI assistance. All data is fictional. Record your own execution, findings and modifications before presenting this as independently completed work.
