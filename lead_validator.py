"""Basic lead data cleaning and validation.

This module uses only Python's standard library.
"""

import re
from typing import Any, Dict, List, Tuple


EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def validate_lead(lead: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    """Return a cleaned copy of a lead and a list of validation errors."""
    cleaned = dict(lead)
    errors: List[str] = []

    name = str(cleaned.get("name", "")).strip()
    email = str(cleaned.get("email", "")).strip().lower()

    cleaned["name"] = name
    cleaned["email"] = email

    if not name:
        errors.append("Name is required.")

    if not email:
        errors.append("Email is required.")
    elif not EMAIL_PATTERN.fullmatch(email):
        errors.append("Email format is invalid.")

    budget = cleaned.get("budget")
    if budget not in (None, ""):
        try:
            numeric_budget = float(budget)
            if numeric_budget <= 0:
                errors.append("Budget must be greater than zero.")
            else:
                cleaned["budget"] = numeric_budget
        except (TypeError, ValueError):
            errors.append("Budget must be a valid number.")

    return cleaned, errors


if __name__ == "__main__":
    sample_lead = {
        "name": "  Alex Morgan ",
        "email": " ALEX@example.com ",
        "budget": "25000",
    }

    normalized_lead, validation_errors = validate_lead(sample_lead)
    print("Cleaned lead:", normalized_lead)
    print("Validation errors:", validation_errors)
