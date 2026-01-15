def career_momentum(signals, stats):
    # Base score (neutral human baseline)
    score = 50

    # Future ownership matters the most
    score += signals["future"] * 8

    # Warmth helps, but caps quickly
    score += min(signals["warmth"] * 4, 20)

    # Deflection hurts more
    score -= abs(signals["deflection"]) * 10

    # Delay kills momentum
    score += signals["delay"] * 6  # strong negative

    # Engagement bonus
    if stats["manager_questions"] > 0:
        score += 5

    # Distance penalty
    if stats["avg_manager_len"] < 6:
        score -= 8

    return max(0, min(100, score))

