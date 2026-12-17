# Failed Login Detection — Python Starter Lab

**Status:** AI-assisted starter lab; learner walkthrough and investigation pending.

## Objective
Practice basic SOC triage by identifying repeated failed authentication attempts in a synthetic log. This lab runs locally with Python 3 and uses only the standard library.

## Run the lab
From this directory:

```sh
python3 analyze_logins.py sample_logins.csv
python3 analyze_logins.py sample_logins.csv --threshold 4
```

The default threshold is three failed logins from the same source across the whole file. The supplied example should flag `192.0.2.10` for three failures affecting two fictional accounts. With a threshold of four, no source should be flagged.

## Investigate
- Explain why repeated failures deserve triage, but are not by themselves proof of an attack.
- Try a different threshold and document the effect on false positives.
- Add another synthetic row and predict the output before running the script.
- Consider how a successful login after multiple failures could change the investigation.
- Write a short analyst summary and list additional evidence needed before escalating.

## Limitations
This is a simple file-wide count, not a time-windowed rule or production detection. It does not validate IP addresses, establish whether any login was malicious, or connect to a real system. A future version could validate timestamps and group events into rolling windows.

All events, account names, and addresses are fictional. The IP addresses use documentation-only ranges. Do not upload private or real authentication logs.

## Skills practiced
Python, CSV parsing, command-line tools, detection logic, evidence-based incident triage.

The code and sample data were generated with AI assistance; completion of the learner exercises should be documented separately.
