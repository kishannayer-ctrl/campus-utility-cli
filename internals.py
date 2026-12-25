import os


def check_cie_eligibility(score: float) -> str:
    """Check CIE eligibility using MIN_CIE_MARKS env variable (default 20)."""
    min_marks = float(os.getenv("MIN_CIE_MARKS", 20))
    if score >= min_marks:
        return f"CIE Score: {score} — Eligible (minimum required: {min_marks})."
    return f"CIE Score: {score} — Not eligible (need {min_marks - score:.1f} more marks)."