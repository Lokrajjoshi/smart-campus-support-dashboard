# Contributing

Thank you for improving the Smart Campus Support Dashboard.

## Before opening a change

- Keep the sample data synthetic; do not add real student or support information.
- Read the project README and existing issues before starting.
- Keep changes focused on dashboard behavior, risk scoring, validation, analytics, or accessibility.

## Local checks

Create a Python 3.11 environment, install the requirements, and run:

```bash
pip install -r requirements.txt
python -m compileall -q app.py database.py data_generator.py risk.py
pytest -q
```

## Pull requests

Please include:

- the problem being solved;
- the files or workflow affected;
- tests run and their result;
- screenshots for visual changes;
- accessibility or privacy considerations.

Do not use real personal data in screenshots, examples, or issue reports.
