import random
import sqlite3

import pandas as pd

from data_generator import generate_cases
from database import add_case, initialise_database, load_cases, update_case_status


def test_generator_is_reproducible_and_valid():
    first = generate_cases(20)
    second = generate_cases(20)
    assert first.equals(second)
    assert first.case_id.is_unique
    assert set(first.status) <= {"Open", "In Progress", "Resolved", "Closed"}
    unresolved = ~first.status.isin(["Resolved", "Closed"])
    assert first.loc[unresolved, "resolution_hours"].isna().all()
    assert first.loc[unresolved, "satisfaction"].isna().all()


def test_generator_does_not_mutate_global_random_state():
    random.seed(314159)
    expected_state = random.getstate()

    generate_cases(10)

    assert random.getstate() == expected_state


def test_generated_snapshot_respects_ticket_lifecycle():
    frame = generate_cases(400)
    resolved = frame.status.isin(["Resolved", "Closed"])
    assert frame.loc[resolved, "resolved_at"].notna().all()
    assert frame.loc[resolved, "resolution_hours"].notna().all()
    assert (frame.loc[resolved, "resolution_hours"] >= frame.loc[resolved, "waiting_hours"]).all()
    assert not frame.loc[~resolved, "reopened"].any()


def test_new_case_persists(tmp_path):
    path = tmp_path / "test.db"
    initialise_database(path)
    before = len(load_cases(path))
    case_id = add_case({"service": "Library", "category": "Book renewal", "priority": "Medium", "title": "Renewal blocked", "description": "The renewal option is unavailable."}, path)
    after = load_cases(path)
    assert len(after) == before + 1
    saved = after[after.case_id == case_id].iloc[0]
    assert saved.status == "Open" and saved.source == "User submitted in app"


def test_database_rejects_invalid_category(tmp_path):
    path = tmp_path / "test.db"
    try:
        add_case({"service": "Library", "category": "Bus pass", "priority": "Low", "title": "Wrong", "description": "Wrong mapping"}, path)
        assert False, "Expected validation error"
    except ValueError as error:
        assert "does not belong" in str(error)


def test_submitted_case_moves_through_service_workflow(tmp_path):
    path = tmp_path / "workflow.db"
    case_id = add_case(
        {"service": "Library", "category": "Book renewal", "priority": "Medium",
         "title": "Renewal blocked", "description": "The renewal option is unavailable."},
        path,
    )

    update_case_status(case_id, "In Progress", db_path=path)
    try:
        update_case_status(case_id, "Open", db_path=path)
        assert False, "Moving an in-progress case backwards should fail"
    except ValueError as error:
        assert "Cannot change" in str(error)
    try:
        update_case_status(case_id, "Resolved", db_path=path)
        assert False, "Resolving without a note should fail"
    except ValueError as error:
        assert "resolution note" in str(error)

    update_case_status(case_id, "Resolved", "Renewal access was restored.", path)
    resolved = load_cases(path).query("case_id == @case_id").iloc[0]
    assert resolved.status == "Resolved"
    assert resolved.resolution_note == "Renewal access was restored."
    assert resolved.resolved_at
    assert resolved.resolution_hours >= 0

    update_case_status(case_id, "In Progress", db_path=path)
    reopened = load_cases(path).query("case_id == @case_id").iloc[0]
    assert reopened.status == "In Progress"
    assert bool(reopened.reopened)
    assert pd.isna(reopened.resolved_at)
    assert reopened.waiting_hours == resolved.waiting_hours


def test_existing_database_gets_new_workflow_columns(tmp_path):
    path = tmp_path / "legacy.db"
    con = sqlite3.connect(path)
    con.execute(
        "CREATE TABLE cases (case_id TEXT PRIMARY KEY, created_at TEXT, status TEXT, source TEXT)"
    )
    con.execute(
        "INSERT INTO cases VALUES ('SCS-0001', '2026-11-20 10:00', 'Open', 'Synthetic baseline')"
    )
    con.commit()
    con.close()

    initialise_database(path)
    con = sqlite3.connect(path)
    columns = {row[1] for row in con.execute("PRAGMA table_info(cases)")}
    con.close()
    assert {"updated_at", "resolution_note"}.issubset(columns)
