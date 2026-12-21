# Contributing to Smart Campus Support Dashboard

Thank you for improving this academic dashboard.

## Before you start

- Keep all examples and sample data synthetic; never add names, student IDs, email addresses, phone numbers, or other personal information.
- Read `README.md`, `PROJECT_WALKTHROUGH.md`, and the relevant existing issues before starting.
- Keep each change focused on dashboard behavior, risk scoring, validation, analytics, accessibility, documentation, or privacy.

## Local checks

Create a Python 3.11 environment, install the requirements, and run:

```bash
pip install -r requirements.txt
python -m compileall -q app.py database.py data_generator.py risk.py
pytest -q
```

## Pull requests

Please include:

- the problem or user scenario being solved;
- the files or workflow affected;
- the validation commands and results;
- screenshots for visual changes;
- accessibility, privacy, and synthetic-data considerations.

Do not use real personal data in screenshots, examples, fixtures, or issue reports. Do not describe the illustrative service targets as official campus commitments.

## Good first contributions

- Add a focused test for a risk-score boundary.
- Improve keyboard or screen-reader clarity without relying on colour alone.
- Clarify a setup or deployment step.
- Add a deterministic synthetic-data validation case.

Small, tested changes are welcome.
