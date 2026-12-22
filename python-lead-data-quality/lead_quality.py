"""Clean, validate, and deduplicate lead records from CSV files."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
FIELDS = ["name", "email", "phone", "budget", "source"]


def normalize_record(record: Dict[str, str]) -> Dict[str, str]:
    """Return a normalized copy without modifying the input mapping."""
    cleaned = {key: (value or "").strip() for key, value in record.items()}
    cleaned["name"] = cleaned.get("name", "").strip()
    cleaned["email"] = cleaned.get("email", "").strip().lower()
    cleaned["phone"] = cleaned.get("phone", "").strip()
    cleaned["source"] = cleaned.get("source", "").strip()
    cleaned["budget"] = cleaned.get("budget", "").strip()
    return cleaned


def validate_record(record: Dict[str, str]) -> List[str]:
    """Return all validation errors for a normalized record."""
    errors: List[str] = []
    if not record.get("name"):
        errors.append("name is required")
    email = record.get("email", "")
    if not email:
        errors.append("email is required")
    elif not EMAIL_RE.fullmatch(email):
        errors.append("email format is invalid")

    budget = record.get("budget", "")
    if budget:
        try:
            amount = float(budget)
            if amount < 0:
                errors.append("budget cannot be negative")
        except ValueError:
            errors.append("budget must be numeric")
    return errors


def process_records(records: Iterable[Dict[str, str]]) -> Tuple[List[Dict[str, str]], List[Dict[str, str]]]:
    """Split records into accepted and rejected rows, marking duplicate emails."""
    accepted: List[Dict[str, str]] = []
    rejected: List[Dict[str, str]] = []
    seen_emails = set()

    for row_number, raw in enumerate(records, start=2):
        record = normalize_record(raw)
        errors = validate_record(record)
        email = record.get("email", "")

        if not errors and email in seen_emails:
            errors.append("duplicate email")

        if errors:
            rejected.append({
                **{field: record.get(field, "") for field in FIELDS},
                "row_number": str(row_number),
                "errors": "; ".join(errors),
            })
            continue

        seen_emails.add(email)
        accepted.append({field: record.get(field, "") for field in FIELDS})

    return accepted, rejected


def write_csv(path: Path, rows: List[Dict[str, str]], fieldnames: List[str]) -> None:
    """Write rows to a new or existing output file with a stable header."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run(input_path: Path, output_dir: Path) -> Dict[str, int]:
    """Process an input CSV and write accepted and rejected outputs."""
    with input_path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = {"name", "email"} - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing required CSV columns: " + ", ".join(sorted(missing)))
        accepted, rejected = process_records(reader)

    write_csv(output_dir / "cleaned_leads.csv", accepted, FIELDS)
    write_csv(output_dir / "rejected_leads.csv", rejected, FIELDS + ["row_number", "errors"])
    return {
        "processed": len(accepted) + len(rejected),
        "accepted": len(accepted),
        "rejected": len(rejected),
        "duplicates": sum("duplicate email" in row["errors"] for row in rejected),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean and validate lead records in a CSV file.")
    parser.add_argument("input", type=Path, help="Path to the source CSV file")
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    args = parser.parse_args()

    try:
        summary = run(args.input, args.output_dir)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")

    print("Lead data quality report")
    for key, value in summary.items():
        print(f"{key.title():>10}: {value}")
    print(f"Outputs: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
