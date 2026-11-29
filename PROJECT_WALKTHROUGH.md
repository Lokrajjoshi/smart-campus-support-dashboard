# Project Walkthrough

## Introduction

**Smart Campus Support & Student Experience Dashboard** looks at how students experience campus support. A ticket may be marked resolved even after a long wait, several handoffs or repeated follow-ups. The dashboard analyses those signals and assigns a transparent experience-risk level.

## Project choices

### Why this topic?

Campus services affect daily student life. Looking only at resolved and open cases can hide delays and repeated effort. This project brings those details into one dashboard.

### What is the main idea?

Ticket status describes the outcome. Waiting time, handoffs, follow-ups, reopenings and satisfaction describe the experience behind that outcome.

### What does real-time mean here?

When a new case is submitted, the app validates it, saves it in SQLite and refreshes the dashboard. The sample records are generated for this project; the app does not read a live university support feed.

### Why Streamlit and SQLite?

Streamlit provides forms, filters, metrics and charts using Python. SQLite stores submitted cases locally without requiring a separate database server.

## Risk score

The score adds points for unresolved cases, long waiting or resolution times, handoffs, follow-ups, reopenings and low satisfaction. Scores under 25 are Low, 25–49 are Medium and 50 or more are High. The score is capped at 100. Missing satisfaction adds no points.

## Sample data and privacy

The project includes 400 reproducible synthetic cases. They contain no student names, IDs, email addresses or phone numbers. Unresolved cases have no resolution time or satisfaction rating; resolved and closed cases have resolution details.

## Recall chain

**Status → Wait → Handoffs → Follow-ups → Reopen → Satisfaction → Risk**

Use this chain to explain why a resolved ticket does not always mean a good experience.
