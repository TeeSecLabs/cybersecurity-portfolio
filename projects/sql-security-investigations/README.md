# SQL Security Investigations — Authentication and Access Events

**Status:** Runnable AI-assisted starter lab. Code and sample results have been evaluated locally; personal walkthrough and independent analysis remain pending.

## Run locally

Requires Python 3.9+; uses only the standard library. From this project directory:

```sh
python3 investigate.py
python3 -m unittest -v test_lab.py
```

## What this demonstrates

A local, in-memory SQLite database with three synthetic tables. The investigation uses JOIN, GROUP BY, HAVING, UNION ALL, filtering, sorting and parameterized values to examine authentication and access events.

## Expected result

At threshold three, the query finds one repeat-failure group for demo_ava (three failures). The timeline contains eight events including a later restricted-resource event. At threshold four there are no qualifying failure groups. Neither a login success nor restricted access by itself establishes unauthorized access.

## Learner exercises

- Read the SQL and explain the difference between WHERE and HAVING.
- Change the threshold, add a fictional event and predict query results.
- Write a query to count restricted-access events by department.
- Write a short investigation note with alternative explanations and additional evidence needed.

## Limitations

Times are normalized UTC strings in the fixed fixture; a real database needs explicit timestamp handling, retention and access controls. The query groups across the selected period, not a rolling detection window. This does not connect to production databases.

## Portfolio integrity

The initial code and fixtures were generated with AI assistance. All data is fictional. Record your own execution, findings and modifications before presenting this as independently completed work.
