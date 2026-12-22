import unittest

from lead_validator import validate_lead


class TestValidateLead(unittest.TestCase):
    def test_normalizes_name_and_email(self):
        lead = {"name": "  Alex Morgan ", "email": " ALEX@example.com "}
        cleaned, errors = validate_lead(lead)

        self.assertEqual(cleaned["name"], "Alex Morgan")
        self.assertEqual(cleaned["email"], "alex@example.com")
        self.assertEqual(errors, [])

    def test_reports_missing_required_fields(self):
        cleaned, errors = validate_lead({"name": " ", "email": ""})

        self.assertEqual(cleaned["name"], "")
        self.assertIn("Name is required.", errors)
        self.assertIn("Email is required.", errors)

    def test_reports_invalid_email(self):
        _, errors = validate_lead({"name": "Alex", "email": "not-an-email"})

        self.assertIn("Email format is invalid.", errors)

    def test_converts_valid_budget_to_number(self):
        cleaned, errors = validate_lead(
            {"name": "Alex", "email": "alex@example.com", "budget": "25000"}
        )

        self.assertEqual(cleaned["budget"], 25000.0)
        self.assertEqual(errors, [])

    def test_rejects_non_positive_budget(self):
        _, errors = validate_lead(
            {"name": "Alex", "email": "alex@example.com", "budget": "0"}
        )

        self.assertIn("Budget must be greater than zero.", errors)

    def test_rejects_non_numeric_budget(self):
        _, errors = validate_lead(
            {"name": "Alex", "email": "alex@example.com", "budget": "unknown"}
        )

        self.assertIn("Budget must be a valid number.", errors)


if __name__ == "__main__":
    unittest.main()
