# Test Evidence

Verification date: 29 November 2026.

## Automated tests

Command:

```bash
pytest -q
```

Result: **8 passed**. The suite checks repeatable data generation, unique case IDs, valid case statuses, lifecycle fields, risk-score boundaries, missing satisfaction handling, case insertion and invalid service/category rejection.

## Application checks

The Streamlit application opened all six pages with **zero exceptions**:

- Overview
- Ticket Explorer
- Service Analytics
- Experience Analytics
- Raise New Case
- About the Project

The new-case form was checked with a non-identifying sample case. It saved case `SCS-0401`, showed the success message, and increased the row count from 400 to 401. The clean 400-case sample database was restored after the check.

## Clean sample values

- Total cases: 400
- Open or in progress: 80
- Resolution rate: 80.0%
- High experience risk: 17
- Poor experience among resolved cases: 20
