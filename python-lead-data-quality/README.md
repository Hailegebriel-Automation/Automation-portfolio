# Lead Data Quality Tool

A command-line data quality utility for cleaning, validating, and deduplicating lead records from CSV files.

## Capabilities

- Normalizes names and email addresses.
- Validates required fields and basic email structure.
- Validates optional budget values and preserves valid numeric values.
- Detects duplicate leads by normalized email.
- Writes accepted records and rejected records to separate CSV files.
- Prints a concise processing summary.
- Includes automated unit tests using Python's standard library.

## Requirements

- Python 3.9+
- No third-party dependencies

## Run

```bash
python lead_quality.py input/leads.csv --output-dir output
```

The tool creates `cleaned_leads.csv`, `rejected_leads.csv`, and prints counts for processed, accepted, rejected, and duplicate rows.

## Input columns

Required: `name`, `email`

Optional: `phone`, `budget`, `source`

Example:

```csv
name,email,phone,budget,source
Alex Morgan, ALEX@example.com ,+1-555-0101,25000,Website
Jamie Lee,jamie@example.com,+1-555-0102,18000,Referral
```

## Test

From this directory:

```bash
python -m unittest discover -s tests -v
```

## Design notes

The tool uses Python's CSV, pathlib, argparse, and unittest modules. Duplicate detection is deterministic and keeps the first valid occurrence of each normalized email. Email validation is a practical format check, not mailbox verification. Input files are never overwritten.
