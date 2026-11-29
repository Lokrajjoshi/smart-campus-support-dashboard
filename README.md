# Smart Campus Support & Student Experience Dashboard

**Student:** Lokraj Joshi  
**Course:** MCA B Python Programming (MCA411-2)  
**Component:** CIA 3

## Project idea

Why can a student still have a poor support experience after a ticket is marked resolved?

The dashboard compares ticket closure with the student's experience. It analyses waiting time, handoffs, follow-ups, reopened cases and satisfaction, then gives each case a clear Low, Medium or High experience-risk score.

## Main features

- Overview of case volume, open cases, resolution rate and experience risk.
- Search and filters in the Ticket Explorer.
- Service and student-experience charts.
- A form to add a campus support case.
- Validation and SQLite storage for submitted cases.
- Dashboard metrics and charts refresh after a case is submitted.
- A visible explanation of the risk score.

## Sample data

The project starts with 400 reproducible synthetic campus support cases. The sample contains no student names, IDs, email addresses or phone numbers. It is provided to demonstrate the dashboard; do not enter real personal information into the sample app.

“Real-time” in this project means that the app validates and saves a new case, then refreshes the dashboard immediately. The app does not use a live university support feed.

## Run the project

Install Python 3.10 or newer. From the project folder, open a terminal and run:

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
- `data/`: sample CSV and SQLite database.
- `tests/`: automated tests.
- `PROJECT_WALKTHROUGH.md`: project explanation.
- `VIVA_PREPARATION.md`: short viva answers.

## GitHub and deployment

Source repository: [Lokrajjoshi/smart-campus-support-dashboard](https://github.com/Lokrajjoshi/smart-campus-support-dashboard)

After the final project update is pushed, deploy `app.py` from the `main` branch using Streamlit Community Cloud. Add the deployed app URL here and submit both URLs in Google Classroom.
