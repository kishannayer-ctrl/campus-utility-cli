def check_attendance(attended: int, total: int, min_pct: float = 85.0) -> str:
    """Return current attendance percentage and classes needed/skippable."""
    if total <= 0:
        return "Total classes must be greater than 0."
    pct = (attended / total) * 100
    if pct >= min_pct:
        return f"Attendance: {pct:.2f}% — Eligible (>= {min_pct}%)."

    needed = 0
    while ((attended + needed) / (total + needed)) * 100 < min_pct:
        needed += 1
    return (
        f"Attendance: {pct:.2f}% — Shortage! "
        f"Attend the next {needed} consecutive class(es) to reach {min_pct}%."
    )
