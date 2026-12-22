import streamlit as st

from components.inputs import render_profile_form
from components.results import render_results
from components.style import CSS
from utils.calculations import out_of_range_notes
from utils.config import MODEL_PATH
from utils.explainability import get_explanation
from utils.model import load_model, make_row
from utils.recommendations import get_recommendations

st.set_page_config(
    page_title="MindScreen | Student Wellbeing",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(CSS, unsafe_allow_html=True)

st.markdown(
    """
    <div class="hero">
        <div>
            <div class="eyebrow"><span class="eyebrow-dot"></span>Student wellbeing · Insight dashboard</div>
            <div class="hero-title">Mind<span>Screen.</span></div>
            <div class="hero-copy">
                See how your everyday habits shape your wellbeing.
                Share a few details about your day to get your score,
                what is affecting it, and simple ways to improve it.
            </div>
        </div>
        <div class="hero-badge">🧠 Instant ML estimate · SHAP explainability</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if not MODEL_PATH.exists():
    st.error(
        f"Model file not found: `{MODEL_PATH.name}`. "
        "Place it in the same folder as `app.py`."
    )
    st.stop()

model = load_model()

left, right = st.columns([0.92, 1.08], gap="large")

with left:
    d = render_profile_form()

if d is not None:
    total_hours = (
        d["usage_hours"]
        + d["study_hours"]
        + d["activity_hours"]
        + d["sleep_hours"]
    )
    if total_hours > 24.0:
        st.error(
            f"Total time entered is {total_hours:.1f} hrs. "
            "Social media, study, physical activity, and sleep together cannot exceed 24 hours."
        )
    else:
        row = make_row(d)
        score = float(model.predict(row)[0])
        st.session_state["result"] = {
            "d": d,
            "score": score,
            "explanation": get_explanation(row),
            "recs": get_recommendations(d, score),
            "notes": out_of_range_notes(d),
        }

with right:
    render_results(st.session_state.get("result"))