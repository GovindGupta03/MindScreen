from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "Mental_Health_Model.pkl"

TOP_COUNTRIES = [
    "Other", "India", "USA", "Canada", "Australia", "UK",
    "Germany", "Mexico", "Turkey", "France",
]

PLATFORMS = [
    "Facebook", "Instagram", "KakaoTalk", "LINE", "LinkedIn", "Snapchat",
    "TikTok", "Twitter", "VKontakte", "WeChat", "WhatsApp", "YouTube",
]

FRIENDLY_NAMES = {
    "Age": "Age",
    "Gender": "Gender",
    "Academic_Level": "Academic level",
    "Most_Used_Platform": "Platform used",
    "Purpose_Of_Use": "Purpose of use",
    "Avg_Daily_Usage_Hours": "Social media usage",
    "Daily_Unlocks": "Daily unlocks",
    "Study_Hours": "Study hours",
    "Physical_Activity_Hours": "Physical activity",
    "Sleep_Hours_Per_Night": "Sleep",
    "Stress_Level": "Stress level",
    "Grouped_country": "Country",
}

UNITS = {
    "Age": " yrs",
    "Avg_Daily_Usage_Hours": " hrs/day",
    "Daily_Unlocks": " unlocks",
    "Study_Hours": " hrs/day",
    "Physical_Activity_Hours": " hrs/day",
    "Sleep_Hours_Per_Night": " hrs/night",
}

TRAIN_RANGES = {
    "Age": (18, 24),
    "Avg_Daily_Usage_Hours": (1.0, 8.8),
    "Daily_Unlocks": (62, 273),
    "Study_Hours": (0.3, 8.3),
    "Sleep_Hours_Per_Night": (3.6, 9.9),
}

PALETTE = {
    "bg": "#0b0b14",
    "panel": "#131324",
    "panel_2": "#191830",
    "input": "#0f0e1c",
    "border": "#262542",
    "border_soft": "#353359",
    "text": "#f1effa",
    "text_soft": "#cbc8e4",
    "muted": "#9592b5",
    "accent": "#9d8eff",
    "accent_hover": "#b5aaff",
    "on_accent": "#100d28",
    "glow": "rgba(130, 112, 255, .18)",
    "good": "#5ee0a4",
    "mid": "#f2bd61",
    "bad": "#f27d72",
    "sleep": "#6c8cff",
    "study": "#5ee0a4",
    "social": "#f27d72",
    "activity": "#f2bd61",
    "other": "#2d2c4a",
}

GOOD = PALETTE["good"]
MID = PALETTE["mid"]
BAD = PALETTE["bad"]