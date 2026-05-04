"""Scoring engine for the NIST CSF 2.0 self-assessment.

For each Function, computes:
    - raw weighted score (sum of answer * weight)
    - max possible weighted score
    - percentage (0-100)
    - implementation tier (Partial / Risk Informed / Repeatable / Adaptive)

Also generates prioritized recommendations: low-scoring questions ordered by
weight (impact). Higher weight + lower answer = higher priority.
"""
from __future__ import annotations

from typing import Any

from .data.questions import FUNCTIONS, QUESTIONS

MAX_ANSWER = 3  # 0..3 scale


def _tier(pct: float) -> str:
    if pct < 25:
        return "Tier 1 — Partial"
    if pct < 50:
        return "Tier 2 — Risk Informed"
    if pct < 80:
        return "Tier 3 — Repeatable"
    return "Tier 4 — Adaptive"


def score(answers: dict[str, int]) -> dict[str, Any]:
    """Compute the assessment result.

    Args:
        answers: mapping of question id -> integer 0..3

    Returns:
        Structured result dict with per-function scores, overall score,
        tier, and prioritized recommendations.
    """
    qmap = {q["id"]: q for q in QUESTIONS}

    per_function: dict[str, dict[str, Any]] = {
        fn: {"name": name, "raw": 0, "max": 0, "answered": 0, "total": 0}
        for fn, name in FUNCTIONS.items()
    }

    recommendations: list[dict[str, Any]] = []

    for q in QUESTIONS:
        fn = q["function"]
        weight = q["weight"]
        per_function[fn]["max"] += MAX_ANSWER * weight
        per_function[fn]["total"] += 1

        if q["id"] in answers:
            ans = max(0, min(MAX_ANSWER, int(answers[q["id"]])))
            per_function[fn]["raw"] += ans * weight
            per_function[fn]["answered"] += 1

            # Generate recommendation if score < 2 (Repeatable)
            if ans < 2:
                gap = MAX_ANSWER - ans
                priority_score = gap * weight  # bigger gap + higher weight = top priority
                recommendations.append({
                    "id": q["id"],
                    "function": fn,
                    "function_name": FUNCTIONS[fn],
                    "category": q["category"],
                    "question": q["text"],
                    "answer": ans,
                    "weight": weight,
                    "priority_score": priority_score,
                    "recommendation": q["recommendation"],
                })

    # Compute percentages and tiers
    total_raw = 0
    total_max = 0
    for fn, d in per_function.items():
        d["pct"] = round(100 * d["raw"] / d["max"], 1) if d["max"] else 0.0
        d["tier"] = _tier(d["pct"])
        total_raw += d["raw"]
        total_max += d["max"]

    overall_pct = round(100 * total_raw / total_max, 1) if total_max else 0.0

    recommendations.sort(key=lambda r: (-r["priority_score"], r["function"]))

    return {
        "overall_pct": overall_pct,
        "overall_tier": _tier(overall_pct),
        "functions": per_function,
        "recommendations": recommendations,
        "total_questions": len(QUESTIONS),
        "answered": sum(d["answered"] for d in per_function.values()),
    }
