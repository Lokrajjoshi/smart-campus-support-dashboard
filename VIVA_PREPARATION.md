# Viva Preparation

## Short introduction

My project is the **Smart Campus Support & Student Experience Dashboard**. It examines why a student may still have a poor support experience after a ticket is marked resolved. The dashboard analyses waiting time, handoffs, follow-ups, reopened cases and satisfaction, then assigns an explainable experience-risk level. A submitted case is validated, saved in SQLite, can be tracked by its case ID, and can move through a simple demonstration service workflow.

## Questions and answers

### Why did you choose this topic?

Campus services affect daily student life. Ticket status alone does not show delays or repeated effort, so this dashboard looks at the experience as well as the outcome.

### What is the main idea?

A resolved ticket can still have Medium or High experience risk if it involved a long wait, handoffs, repeated follow-ups, reopening or a low satisfaction rating.

### What does real-time mean in this project?

When a case is submitted, the app validates it, saves it in SQLite and refreshes its metrics and charts. A case ID can be used to look up its status. The demonstration queue can move a submitted case to In Progress or Resolved; a resolution note is required. The sample dataset is not a live university feed.

### How does the request workflow work?

The selected service maps to a department. The service queue displays requests submitted in the app. Status changes are checked against allowed steps, recorded in SQLite, and reflected in the dashboard. A resolved case can be reopened; that sets the reopened flag and clears its current resolution fields.

### What are the service target times?

They are project-defined examples used to demonstrate prioritisation: Critical 4 hours, High 24 hours, Medium 48 hours and Low 72 hours. They are not official university service-level agreements.

### Can this be used as an official campus service?

No. The project uses synthetic baseline records and local SQLite. The demo queue has no staff sign-in. Public deployment needs durable managed storage and protected staff access; the current app is not connected to university systems and should not receive real or confidential requests.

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

I ran the automated tests for the sample data, risk scoring, request validation, SQLite persistence and status workflow. I also checked that all six pages open without a Streamlit exception and that a non-identifying demo request can be submitted, tracked and updated.

### What could be added in a future version?

With approval and real operational requirements, a future version could add authenticated staff roles, durable managed database storage, requester notifications, and university-approved service targets.

## Viva demonstration sequence

1. Show the Overview and explain the experience-risk metric.
2. Submit a non-identifying example request and note its generated case ID.
3. Use Request Explorer to look up the case and show its automatic service-to-department route.
4. Move it to In Progress, then resolve it with a short resolution note.
5. Point out the refreshed case status, resolution details and dashboard counts.
6. State that the initial records and target times are illustrative and that this is not connected to live university systems.

## Recall chain

**Status → Wait → Handoffs → Follow-ups → Reopen → Satisfaction → Risk**
