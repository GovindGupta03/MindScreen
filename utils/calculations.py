from utils.config import BAD, GOOD, MID, TRAIN_RANGES


def score_band(score: float) -> tuple[str, str, str]:
    if score >= 7.5:
        return (
            "Healthy range",
            GOOD,
            "Your current routine supports strong student wellbeing. Keep protecting your sleep and offline time.",
        )
    if score >= 5.5:
        return (
            "Moderate range",
            MID,
            "You have a solid base, with a couple of small habit shifts that could noticeably lift your score.",
        )
    return (
        "Needs attention",
        BAD,
        "A few daily habits are weighing down your score. Start with one small, manageable change today.",
    )


def out_of_range_notes(d: dict) -> list[str]:
    checks = {
        "Age": ("age", "Age"),
        "Avg_Daily_Usage_Hours": ("usage_hours", "Social media usage"),
        "Daily_Unlocks": ("unlocks", "Daily unlocks"),
        "Study_Hours": ("study_hours", "Study hours"),
        "Sleep_Hours_Per_Night": ("sleep_hours", "Sleep"),
    }
    notes = []
    for col, (key, label) in checks.items():
        lo, hi = TRAIN_RANGES[col]
        if not lo <= d[key] <= hi:
            notes.append(
                f"{label} ({d[key]:g}) is outside the usual range of {lo:g}–{hi:g}, so your score may be less accurate."
            )
    return notes