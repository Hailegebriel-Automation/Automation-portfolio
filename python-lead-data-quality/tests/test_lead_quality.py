import tempfile
import unittest
from pathlib import Path

from lead_quality import normalize_record, process_records, run, validate_record


class LeadQualityTests(unittest.TestCase):
    def test_normalizes_email_and_whitespace(self):
        row = normalize_record({"name": " Alex ", "email": " ALEX@Example.com "})
        self.assertEqual(row["name"], "Alex")
        self.assertEqual(row["email"], "alex@example.com")

    def test_valid_record_has_no_errors(self):
        row = normalize_record({"name": "Alex", "email": "alex@example.com", "budget": "1200"})
        self.assertEqual(validate_record(row), [])

    def test_invalid_budget_is_reported(self):
        row = normalize_record({"name": "Alex", "email": "alex@example.com", "budget": "unknown"})
        self.assertIn("budget must be numeric", validate_record(row))

    def test_duplicate_email_is_rejected(self):
        rows = [
            {"name": "Alex", "email": "alex@example.com"},
            {"name": "Alex Two", "email": " ALEX@example.com "},
        ]
        accepted, rejected = process_records(rows)
        self.assertEqual(len(accepted), 1)
        self.assertEqual(rejected[0]["errors"], "duplicate email")

    def test_csv_pipeline_writes_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "leads.csv"
            source.write_text(
                "name,email,budget\nAlex,alex@example.com,100\n,broken,abc\n",
                encoding="utf-8",
            )
            summary = run(source, root / "out")
            self.assertEqual(summary["processed"], 2)
            self.assertEqual(summary["accepted"], 1)
            self.assertEqual(summary["rejected"], 1)
            self.assertTrue((root / "out" / "cleaned_leads.csv").exists())
            self.assertTrue((root / "out" / "rejected_leads.csv").exists())


if __name__ == "__main__":
    unittest.main()
