import joblib
import pandas as pd
import streamlit as st

from utils.config import MODEL_PATH


@st.cache_resource(show_spinner="Getting things ready...")
def load_model():
    return joblib.load(MODEL_PATH)


def make_row(d: dict, **changes) -> pd.DataFrame:
    row = {
        "Age": d["age"],
        "Gender": d["gender"],
        "Academic_Level": d["academic_level"],
        "Most_Used_Platform": d["platform"],
        "Purpose_Of_Use": d["purpose"],
        "Avg_Daily_Usage_Hours": d["usage_hours"],
        "Daily_Unlocks": d["unlocks"],
        "Study_Hours": d["study_hours"],
        "Physical_Activity_Hours": d["activity_hours"],
        "Sleep_Hours_Per_Night": d["sleep_hours"],
        "Stress_Level": d["stress"],
        "Grouped_country": d["country"],
    }
    row.update(changes)
    return pd.DataFrame([row])