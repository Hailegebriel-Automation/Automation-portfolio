# Python Lead Intake Validator

A small beginner-friendly Python project that checks lead information before it is added to a CRM or automation workflow.

## What it does

- Trims unnecessary spaces from submitted values.
- Normalizes email addresses to lowercase.
- Checks that a name and email address are present.
- Performs a basic email-format check.
- Checks that an optional budget is a positive number.
- Returns clear validation errors instead of silently accepting invalid data.

## Example

```python
from lead_validator import validate_lead

lead = {
    "name": "  Alex Morgan ",
    "email": " ALEX@example.com ",
    "budget": "25000"
}

clean_lead, errors = validate_lead(lead)

print(clean_lead)
print(errors)
```

Expected cleaned email: `alex@example.com`

## Run the tests

Python 3.9 or newer is recommended. No third-party packages are required.

```bash
python -m unittest -v
```

## Project structure

- `lead_validator.py` — validation and normalization functions.
- `test_lead_validator.py` — unit tests using Python's built-in unittest framework.

## Scope and limitations

This is a learning and portfolio project. It demonstrates basic Python functions, dictionaries, string handling, conditional logic, validation, and unit testing. The email check is intentionally simple and is not a complete email verification service. It does not connect to a live CRM or send messages.
