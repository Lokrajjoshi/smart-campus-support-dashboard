# Viva Preparation

## Short introduction

My project is the **Smart Campus Support & Student Experience Dashboard**. It examines why a student may still have a poor support experience after a ticket is marked resolved. The dashboard analyses waiting time, handoffs, follow-ups, reopened cases and satisfaction, then assigns an explainable experience-risk level. A submitted case is validated, saved in SQLite and included in the updated dashboard.

## Questions and answers

### Why did you choose this topic?

Campus services affect daily student life. Ticket status alone does not show delays or repeated effort, so this dashboard looks at the experience as well as the outcome.

### What is the main idea?

A resolved ticket can still have Medium or High experience risk if it involved a long wait, handoffs, repeated follow-ups, reopening or a low satisfaction rating.

### What does real-time mean in this project?

When a case is submitted, the app validates it, saves it in SQLite and refreshes its metrics and charts. The sample dataset is not a live university feed.

### Why did you use Streamlit?

Streamlit lets me build an interactive Python application with forms, filters, metrics and charts.

### Why did you use SQLite?

SQLite stores submitted cases in a local database and supports validation without a separate database server.

### How is the risk score calculated?

The app adds points for unresolved status, long wait or resolution time, handoffs, follow-ups, reopening and low satisfaction. Scores are capped at 100: below 25 is Low, 25–49 is Medium and 50 or more is High.

### What happens if satisfaction is missing?

It adds no points because a missing rating does not prove that the student was dissatisfied. An unresolved case gets points separately because its outcome is uncertain.

### Is the sample data real?

No. It is a reproducible set of 400 synthetic campus support cases created for this project. It contains no personal student information.

### How did you test the project?

I ran the automated tests and checked that each page opens without a Streamlit exception. I also checked that submitting a valid case saves it and updates the dashboard.

### What could be added in a future version?

The dashboard could include a term-by-term comparison, a CSV export or more campus service categories.

## Recall chain

**Status → Wait → Handoffs → Follow-ups → Reopen → Satisfaction → Risk**
