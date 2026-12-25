def calculate_sgpa(credits: list[float], grade_points: list[float]) -> float:
    """Calculate weighted SGPA from matching lists of credits and grade points."""
    if not credits or len(credits) != len(grade_points):
        raise ValueError("Credits and grade points must be non-empty and equal length.")
    total_credits = sum(credits)
    if total_credits <= 0:
        raise ValueError("Total credits must be greater than 0.")
    weighted_sum = sum(c * gp for c, gp in zip(credits, grade_points))
    return weighted_sum / total_credits