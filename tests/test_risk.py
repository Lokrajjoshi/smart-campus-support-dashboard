import pandas as pd
import pytest

from risk import add_risk_columns, score_experience_risk


def base_case(**changes):
    case = {"status": "Closed", "waiting_hours": 2, "resolution_hours": 5,
            "follow_ups": 0, "handoffs": 0, "reopened": False, "satisfaction": 5}
    case.update(changes)
    return case


def test_low_risk_case():
    score, level, _ = score_experience_risk(base_case())
    assert score == 0 and level == "Low"


def test_unresolved_and_missing_satisfaction():
    score, level, reasons = score_experience_risk(base_case(status="Open", satisfaction=None))
    assert score == 25 and level == "Medium"
    assert all("satisfaction" not in reason for reason in reasons)


def test_high_risk_resolved_case_is_explainable():
    score, level, reasons = score_experience_risk(base_case(waiting_hours=60, resolution_hours=100, follow_ups=3, handoffs=3, reopened=True, satisfaction=1))
    assert score == 100 and level == "High"
    assert len(reasons) == 6


def test_dataframe_columns_added():
    result = add_risk_columns(pd.DataFrame([base_case()]))
    assert {"risk_score", "risk_level", "risk_reasons"}.issubset(result.columns)


def test_waiting_time_thresholds_are_exclusive():
    at_threshold, _, _ = score_experience_risk(base_case(waiting_hours=8))
    above_threshold, _, reasons = score_experience_risk(base_case(waiting_hours=8.01))

    assert at_threshold == 0
    assert above_threshold == 5
    assert "waiting time is over 8 hours (+5)" in reasons


def test_resolution_time_thresholds_are_exclusive():
    at_threshold, _, _ = score_experience_risk(base_case(resolution_hours=24))
    above_threshold, _, reasons = score_experience_risk(base_case(resolution_hours=24.01))

    assert at_threshold == 0
    assert above_threshold == 8
    assert "resolution time is over 24 hours (+8)" in reasons


def test_closed_case_without_satisfaction_explains_missing_input():
    score, level, reasons = score_experience_risk(base_case(satisfaction=None))

    assert score == 0
    assert level == "Low"
    assert reasons == ["satisfaction not submitted (+0)"]


@pytest.mark.parametrize("field", ["waiting_hours", "resolution_hours"])
@pytest.mark.parametrize("value", [-0.01, float("inf"), float("-inf"), "invalid"])
def test_time_metrics_reject_invalid_values(field, value):
    with pytest.raises(ValueError, match=field):
        score_experience_risk(base_case(**{field: value}))


def test_required_waiting_time_rejects_nan():
    with pytest.raises(ValueError, match="waiting_hours"):
        score_experience_risk(base_case(waiting_hours=float("nan")))


@pytest.mark.parametrize("field", ["follow_ups", "handoffs"])
@pytest.mark.parametrize("value", [-1, 1.5, float("inf"), float("nan"), "invalid"])
def test_counts_reject_invalid_values(field, value):
    with pytest.raises(ValueError, match=field):
        score_experience_risk(base_case(**{field: value}))


@pytest.mark.parametrize("value", [0, 6, 1.5, float("inf"), "invalid", True])
def test_satisfaction_rejects_invalid_ratings(value):
    with pytest.raises(ValueError, match="satisfaction"):
        score_experience_risk(base_case(satisfaction=value))


@pytest.mark.parametrize("rating", [1, 5])
def test_satisfaction_boundary_ratings_remain_valid(rating):
    score_experience_risk(base_case(satisfaction=rating))


def test_missing_resolution_time_and_missing_counts_use_supported_defaults():
    case = base_case(resolution_hours=float("nan"))
    case.pop("follow_ups")
    case.pop("handoffs")

    assert score_experience_risk(case) == (0, "Low", ["no experience-risk signals detected"])
