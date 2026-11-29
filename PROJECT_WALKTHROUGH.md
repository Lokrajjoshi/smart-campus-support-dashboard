# Project Walkthrough

## Introduction

**Smart Campus Support & Student Experience Dashboard** looks at how students experience campus support. A ticket may be marked resolved even after a long wait, several handoffs or repeated follow-ups. The dashboard analyses those signals and assigns a transparent experience-risk level.

## Project choices

### Why this topic?

Campus services affect daily student life. Looking only at resolved and open cases can hide delays and repeated effort. This project brings those details into one dashboard.

### What is the main idea?

Ticket status describes the outcome. Waiting time, handoffs, follow-ups, reopenings and satisfaction describe the experience behind that outcome.

### What does real-time mean here?

When a new case is submitted, the app validates it, saves it in SQLite and refreshes the dashboard. A submitted case can be looked up by its case ID and moved through Open, In Progress and Resolved. A resolution note is required when resolving it. The sample records are generated for this project; the app does not read a live university support feed.

### Why Streamlit and SQLite?

Streamlit provides forms, filters, metrics and charts using Python. SQLite stores submitted cases locally without requiring a separate database server.

## Risk score

The score adds points for unresolved cases, long waiting or resolution times, handoffs, follow-ups, reopenings and low satisfaction. Scores under 25 are Low, 25–49 are Medium and 50 or more are High. The score is capped at 100. Missing satisfaction adds no points.

## Service desk demonstration

New requests are routed to the department mapped to the selected campus service. The Request Explorer shows submitted requests in a demonstration queue. It can update a request's status and records the update time and a short resolution note. Reopening a resolved request sets its reopened flag. The queue has no staff sign-in, so it is for a local academic demonstration with synthetic/non-identifying examples only.

The dashboard also compares open-request age and completed resolution time with project-defined targets (Critical 4h, High 24h, Medium 48h, Low 72h). These targets demonstrate prioritisation; they are not official university service commitments.

## Sample data and privacy

The project includes 400 reproducible synthetic cases. They contain no student names, IDs, email addresses or phone numbers. Unresolved cases have no resolution time or satisfaction rating; resolved and closed cases have resolution details.

For real public use, this prototype would need durable managed storage and authenticated, role-protected staff access. Streamlit Community Cloud does not guarantee persistence of data saved to local files. Do not use the deployed demonstration for real support requests.

## Recall chain

**Status → Wait → Handoffs → Follow-ups → Reopen → Satisfaction → Risk**

Use this chain to explain why a resolved ticket does not always mean a good experience.
