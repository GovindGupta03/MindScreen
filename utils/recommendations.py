import logging

from utils.model import load_model, make_row

logger = logging.getLogger("mindscreen")


def get_recommendations(d: dict, base_score: float, max_items: int = 4) -> list[dict]:
    model = load_model()
    ideas = []

    if d["sleep_hours"] < 7:
        ideas.append((
            "Sleep",
            {"Sleep_Hours_Per_Night": 7},
            f"😴 You sleep about {d['sleep_hours']:g} hrs a night. Aim for 7+ hrs with a fixed bedtime",
        ))
    if d["usage_hours"] > 4:
        target = max(2, round(d["usage_hours"] - 2, 1))
        ideas.append((
            "Social media usage",
            {"Avg_Daily_Usage_Hours": target},
            f"📱 You use social media {d['usage_hours']:g} hrs a day. Cut down to around {target:g} hrs (app timers help)",
        ))
    if d["unlocks"] > 80:
        ideas.append((
            "Daily unlocks",
            {"Daily_Unlocks": 60},
            f"🔔 You unlock your phone {d['unlocks']} times a day. Turn off non-important notifications to get near 60",
        ))
    if d["activity_hours"] < 1:
        ideas.append((
            "Physical activity",
            {"Physical_Activity_Hours": 1},
            f"🏃 You are active {d['activity_hours']:g} hrs a day. Even a 1 hr walk or workout counts",
        ))
    if d["study_hours"] > 9:
        ideas.append((
            "Study hours",
            {"Study_Hours": 8},
            f"📚 You study {d['study_hours']:g} hrs a day. Take proper breaks and stay near 8 hrs",
        ))
    if d["stress"] in ("High", "Very High"):
        lower = "Medium" if d["stress"] == "High" else "High"
        ideas.append((
            "Stress level",
            {"Stress_Level": lower},
            f"🧘 Your stress is {d['stress'].lower()}. Short breaks, breathing exercises or talking to a friend can bring it down",
        ))

    recs = []
    for factor, change, text in ideas:
        try:
            new_score = float(model.predict(make_row(d, **change))[0])
            gain = round(new_score - base_score, 2)
        except Exception as e:
            logger.warning("what-if failed for %s: %s", factor, e)
            gain = 0
        if gain < 0.05:
            gain = 0
        recs.append({"factor": factor, "message": text + ".", "gain": gain})

    recs.sort(key=lambda r: r["gain"], reverse=True)
    if not recs:
        recs.append({
            "factor": "Overall",
            "gain": 0,
            "message": "👍 Your habits look balanced. Keep your sleep, activity and screen time like this.",
        })
    return recs[:max_items]