"""Tests for the CSF scoring engine."""
import pytest

from app.scoring import score
from app.data.questions import QUESTIONS


def test_empty_answers_gives_zero():
    result = score({})
    assert result["overall_pct"] == 0.0
    assert result["overall_tier"] == "Tier 1 — Partial"
    assert result["answered"] == 0
    assert result["recommendations"] == []


def test_perfect_answers_gives_max():
    answers = {q["id"]: 3 for q in QUESTIONS}
    result = score(answers)
    assert result["overall_pct"] == 100.0
    assert result["overall_tier"] == "Tier 4 — Adaptive"
    assert result["recommendations"] == []
    for fn in result["functions"].values():
        assert fn["pct"] == 100.0


def test_partial_answers_generate_recommendations():
    # answer just one question with a 0 to trigger a recommendation
    answers = {QUESTIONS[0]["id"]: 0}
    result = score(answers)
    assert len(result["recommendations"]) == 1
    rec = result["recommendations"][0]
    assert rec["id"] == QUESTIONS[0]["id"]
    assert rec["priority_score"] == QUESTIONS[0]["weight"] * 3


def test_recommendations_sorted_by_priority():
    # All zeros -> all questions become recommendations sorted by weight*gap
    answers = {q["id"]: 0 for q in QUESTIONS}
    result = score(answers)
    priorities = [r["priority_score"] for r in result["recommendations"]]
    assert priorities == sorted(priorities, reverse=True)


def test_invalid_answer_clamped():
    answers = {QUESTIONS[0]["id"]: 99}
    result = score(answers)
    # 99 should clamp to MAX_ANSWER (3); no recommendation should appear
    assert all(r["id"] != QUESTIONS[0]["id"] for r in result["recommendations"])


def test_negative_answer_clamped():
    answers = {QUESTIONS[0]["id"]: -5}
    result = score(answers)
    rec_ids = [r["id"] for r in result["recommendations"]]
    assert QUESTIONS[0]["id"] in rec_ids


def test_function_scores_independent():
    # Answer all GV questions perfectly, leave others blank
    gv_answers = {q["id"]: 3 for q in QUESTIONS if q["function"] == "GV"}
    result = score(gv_answers)
    assert result["functions"]["GV"]["pct"] == 100.0
    assert result["functions"]["ID"]["pct"] == 0.0
    assert result["functions"]["PR"]["pct"] == 0.0


def test_repeatable_threshold():
    # Answer all questions at level 2 (Repeatable)
    answers = {q["id"]: 2 for q in QUESTIONS}
    result = score(answers)
    # 2/3 = 66.7% -> Tier 3 Repeatable (50-79%)
    assert result["overall_pct"] > 50
    assert result["overall_pct"] < 80
    assert "Repeatable" in result["overall_tier"]
    # Level 2 is the threshold — no recommendations triggered
    assert result["recommendations"] == []
