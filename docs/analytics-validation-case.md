# Analytics validation case

This case gives contributors a small, repeatable way to verify that student-support summaries remain aligned with their source records.

## Scenario

Use a fixed set of three records:

| Record | Status | Priority |
| --- | --- | --- |
| S-101 | Open | High |
| S-102 | Resolved | Medium |
| S-103 | Open | Low |

## Expected result

A correct summary reports:

- total records: **3**
- open records: **2**
- resolved records: **1**
- high-priority records: **1**

## Validation steps

1. Load the fixed records through the dashboard's normal input path.
2. Compare the displayed totals with the expected result above.
3. Repeat the check after refreshing the page.
4. Record any mismatch with the input data, browser, and reproduction steps.

## Contributor task

Turn this case into an automated regression assertion using the repository's existing test conventions. Keep the fixture deterministic and avoid changing production behavior as part of the documentation-only starter task.

The purpose is to demonstrate data quality, reporting accuracy, and a repeatable validation workflow.