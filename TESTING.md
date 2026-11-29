# Test Evidence

Verification date: 29 November 2026.

## Automated tests

Command run from the project folder:

```bash
python -m pytest -q
```

Result: **10 passed** in the project virtual environment. Coverage includes repeatable synthetic data, lifecycle fields, experience-risk scoring, case insertion, invalid service/category rejection, status transitions, required resolution notes, reopening, and adding workflow columns to an existing database.

Python syntax compilation also completed successfully for `app.py` and `database.py`.

## Streamlit page check

Streamlit AppTest loaded each of the six pages without exceptions:

- Overview
- Request Explorer
- Service Performance
- Experience Signals
- Raise a Request
- About

Submitting without privacy confirmation or with a missing required field displayed the correct validation error and kept the entered text. A valid submit saved a new case and reset the form. An isolated end-to-end check then displayed the case in Request Explorer, advanced it to In Progress and Resolved with a resolution note, retrieved its status by case ID, and reloaded all six pages after the update. No Streamlit exceptions occurred.

## Environment note

The available verification environment ran Python 3.12.14. The code uses Python features available in the requested Python 3.11 setup, but this environment did not provide Python 3.11 for a direct version-specific run. Run the same test command in the project's Python 3.11 virtual environment before submission.

## Sample data

The built-in records are synthetic. No live university feed or official service target is used. Do not submit real personal or confidential data to the demo application.
