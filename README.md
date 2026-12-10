# Smart Campus Support & Student Experience Dashboard

[![Dashboard Quality Gate](https://github.com/Lokrajjoshi/smart-campus-support-dashboard/actions/workflows/quality-gate.yml/badge.svg)](https://github.com/Lokrajjoshi/smart-campus-support-dashboard/actions/workflows/quality-gate.yml)

## Project idea

Why can a student still have a poor support experience after a ticket is marked resolved?

The dashboard compares ticket closure with the student's experience. It analyses waiting time, handoffs, follow-ups, reopened cases and satisfaction, then gives each case a clear Low, Medium or High experience-risk score.

## Main features

- Overview of case volume, open cases, resolution rate and experience risk.
- Search and filters in the Request Explorer.
- Service and student-experience charts.
- A form to add a campus support case.
- Form validation and SQLite storage for submitted cases.
- Case ID lookup and a demonstration queue for updating submitted-case status.
- Resolution notes, status timestamps and reopened-case tracking.
- Dashboard metrics and charts refresh after a case is submitted or updated.
- Transparent experience-risk explanations and illustrative priority targets.
- A visible explanation of the risk score.

## Sample data

The project starts with 400 reproducible synthetic campus support cases. The sample contains no student names, IDs, email addresses or phone numbers. It is provided to demonstrate the dashboard; do not enter real personal information into the sample app.

“Real-time” in this project means that the app validates and saves a new case, then refreshes the dashboard immediately. The app does not use a live university support feed.

The Critical (4h), High (24h), Medium (48h) and Low (72h) targets are examples defined for this project. They are not official campus service commitments. The service desk controls have no staff authentication and are for a local academic demonstration only. Do not enter personal or confidential data.

SQLite stores data in `data/campus_support.db` during local use. Streamlit Community Cloud does not guarantee that files stored on its local filesystem persist, so this demo must not be used for real support requests. Real deployment would require durable managed storage and protected staff access.

## Run the project

Install Python 3.11. From the project folder, open a terminal and run:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens in your browser. To run the automated checks:

```bash
pytest -q
```

## Risk score

| Signal | Points |
|---|---:|
| Case is unresolved | +25 |
| Waiting more than 8 / 24 / 48 hours | +5 / +12 / +20 |
| Resolution more than 24 / 72 hours | +8 / +15 |
| 1 / 2 / 3 or more handoffs | +3 / +8 / +15 |
| 1 / 2 / 3 or more follow-ups | +4 / +9 / +15 |
| Reopened case | +15 |
| Satisfaction 3 / 1–2 | +8 / +20 |

Scores are capped at 100. Low is 0–24, Medium is 25–49 and High is 50–100. Missing satisfaction adds no negative points.

## Project files

- `app.py`: Streamlit pages, charts, filters and case form.
- `data_generator.py`: reproducible sample case generator.
- `database.py`: SQLite storage and input validation.
- `risk.py`: experience-risk scoring.
- `data/`: generated sample CSV; the local SQLite database is created automatically on first run.
- `tests/`: automated tests.
- `PROJECT_WALKTHROUGH.md`: project explanation.
- `VIVA_PREPARATION.md`: short viva answers.
- `DEPLOYMENT.md`: local run and Streamlit deployment instructions.

## Quality, accessibility and privacy checklist

Before sharing or deploying the dashboard, verify:

- Run `pytest -q` and keep the result attached to the change or release notes.
- Test the Overview, Request Explorer, Service Performance, Experience Signals, Raise a Request and About pages with keyboard navigation.
- Confirm the dashboard remains understandable without relying on chart colour alone: risk labels, status text and table values should remain visible.
- Submit only synthetic examples; never enter names, student IDs, email addresses or phone numbers.
- Treat the SQLite file as local demo storage, not as a production support system.
- Recheck the illustrative target disclaimer before presenting metrics to stakeholders.

This checklist keeps the project’s evidence, accessibility and privacy boundaries visible alongside the implementation.

## GitHub and deployment

Source repository: [Lokrajjoshi/smart-campus-support-dashboard](https://github.com/Lokrajjoshi/smart-campus-support-dashboard)

Deployment steps are in [`DEPLOYMENT.md`](DEPLOYMENT.md). Community Cloud deploys from GitHub, so the final project files must be pushed to the repository first. The app entry point is `app.py` at the repository root.
