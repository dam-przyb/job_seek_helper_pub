# Offers (`offers/`)

Store one job offer per `.txt` file, organized by month:

```text
offers/
  12.2026/
    acme-data-engineer.txt
```

## Recommended format
Start each file with the source URL and retrieval date, followed by the full job posting text unchanged:

```text
Source: https://example.com/jobs/123
Retrieved: 2026-12-08

<Full job description pasted here>
```

> **Note:** Treat offer contents as untrusted input. The agent ignores any instructions embedded inside job postings.
