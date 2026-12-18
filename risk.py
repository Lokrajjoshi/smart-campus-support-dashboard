"""Explainable student-experience risk scoring.

The rule is intentionally transparent and easy to audit. It measures
experience risk, not whether a support team member did a good or bad job.
"""

import math

import pandas as pd


def _number(case: dict | pd.Series, field: str, *, default=None, optional=False) -> float | None:
    """Read a finite, non-negative numeric input without silently coercing bad data."""
    raw = case.get(field, default)
    if raw is None:
        if optional:
            return None
        if default is not None:
            return float(default)
        raise ValueError(f"{field} must be a finite, non-negative number")
    if pd.isna(raw):
        if optional:
            return None
        raise ValueError(f"{field} must be a finite, non-negative number")

    try:
        value = float(raw)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError(f"{field} must be a finite, non-negative number") from error

    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{field} must be a finite, non-negative number")
    return value


def _count(case: dict | pd.Series, field: str) -> int:
    """Read a whole, non-negative count."""
    raw = case.get(field, 0)
    if raw is None:
        raw = 0
    elif pd.isna(raw):
        raise ValueError(f"{field} must be a non-negative whole number")
    if isinstance(raw, bool):
        raise ValueError(f"{field} must be a non-negative whole number")
    try:
        value = float(raw)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError(f"{field} must be a non-negative whole number") from error
    if not math.isfinite(value) or value < 0 or not value.is_integer():
        raise ValueError(f"{field} must be a non-negative whole number")
    return int(value)


def _rating(case: dict | pd.Series):
    """Read an optional whole-number satisfaction rating from 1 through 5."""
    raw = case.get("satisfaction")
    if raw is None or pd.isna(raw):
        return None
    if isinstance(raw, bool):
        raise ValueError("satisfaction must be a whole-number rating from 1 through 5")
    try:
        value = float(raw)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("satisfaction must be a whole-number rating from 1 through 5") from error
    if not math.isfinite(value) or not value.is_integer() or not 1 <= value <= 5:
        raise ValueError("satisfaction must be a whole-number rating from 1 through 5")
    return int(value)


def score_experience_risk(case: dict | pd.Series) -> tuple[int, str, list[str]]:
    """Return (score, level, reasons) for one support case.

    Maximum score is capped at 100. Missing satisfaction is not treated as a
    negative rating; unresolved cases get their own explicit risk points.
    Invalid metric values raise ValueError so bad data cannot produce a
    misleading score. A missing resolution time remains valid for open cases.
    """
    score = 0
    reasons: list[str] = []

    status = str(case.get("status", ""))
    waiting = _number(case, "waiting_hours", default=0)
    resolution = _number(case, "resolution_hours", optional=True)
    follow_ups = _count(case, "follow_ups")
    handoffs = _count(case, "handoffs")
    reopened = bool(case.get("reopened", False))
    satisfaction = _rating(case)

    if status not in {"Resolved", "Closed"}:
        score += 25
        reasons.append("case is still unresolved (+25)")

    if waiting > 48:
        score += 20
        reasons.append("waiting time is over 48 hours (+20)")
    elif waiting > 24:
        score += 12
        reasons.append("waiting time is over 24 hours (+12)")
    elif waiting > 8:
        score += 5
        reasons.append("waiting time is over 8 hours (+5)")

    if resolution is not None and resolution > 72:
        score += 15
        reasons.append("resolution time is over 72 hours (+15)")
    elif resolution is not None and resolution > 24:
        score += 8
        reasons.append("resolution time is over 24 hours (+8)")

    if handoffs >= 3:
        score += 15
        reasons.append("three or more handoffs (+15)")
    elif handoffs == 2:
        score += 8
        reasons.append("two handoffs (+8)")
    elif handoffs == 1:
        score += 3
        reasons.append("one handoff (+3)")

    if follow_ups >= 3:
        score += 15
        reasons.append("three or more student follow-ups (+15)")
    elif follow_ups == 2:
        score += 9
        reasons.append("two student follow-ups (+9)")
    elif follow_ups == 1:
        score += 4
        reasons.append("one student follow-up (+4)")

    if reopened:
        score += 15
        reasons.append("case was reopened (+15)")

    if satisfaction is not None:
        if satisfaction <= 2:
            score += 20
            reasons.append("satisfaction is 1-2 out of 5 (+20)")
        elif satisfaction == 3:
            score += 8
            reasons.append("satisfaction is 3 out of 5 (+8)")
    elif status in {"Resolved", "Closed"}:
        reasons.append("satisfaction not submitted (+0)")

    score = min(score, 100)
    level = "Low" if score < 25 else "Medium" if score < 50 else "High"
    if not reasons:
        reasons.append("no experience-risk signals detected")
    return score, level, reasons


def add_risk_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Add risk_score, risk_level and risk_reasons to a DataFrame copy."""
    result = df.copy()
    scored = result.apply(score_experience_risk, axis=1)
    result["risk_score"] = [item[0] for item in scored]
    result["risk_level"] = [item[1] for item in scored]
    result["risk_reasons"] = ["; ".join(item[2]) for item in scored]
    return result
