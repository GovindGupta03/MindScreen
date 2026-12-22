import streamlit as st

from utils.config import PLATFORMS, TOP_COUNTRIES


def hours_minutes_input(label: str, key: str, default_hours: int, default_minutes: int = 0) -> float:
    st.markdown(f"**{label}**")
    hour_col, minute_col = st.columns(2)
    with hour_col:
        hours = st.number_input(
            "Hours", min_value=0, max_value=24, value=default_hours,
            step=1, key=f"{key}_hours",
        )
    with minute_col:
        minutes = st.number_input(
            "Minutes", min_value=0, max_value=59, value=default_minutes,
            step=1, key=f"{key}_minutes",
            help="Enter 0 to 59 minutes.",
        )
    if hours == 24 and minutes > 0:
        st.warning("At 24 hours, minutes must be 0.")
        minutes = 0
    st.caption(f"Selected: **{hours} h {minutes:02d} min**")
    return float(hours) + float(minutes) / 60.0


def render_profile_form() -> dict | None:
    st.markdown('<div class="section-kicker">01 / Your profile</div>', unsafe_allow_html=True)
    st.markdown("### Tell us about yourself")
    st.caption("It takes about a minute. Answer as honestly as you can.")

    with st.form("student_form"):
        with st.container(border=True):
            st.markdown(
                '<div class="card-header"><div class="card-title">Personal details</div>'
                '<div class="card-sub">A few basics about you</div></div>',
                unsafe_allow_html=True,
            )
            c1, c2 = st.columns(2)
            age = c1.number_input("Age", min_value=10, max_value=100, value=21, step=1)
            gender = c2.selectbox("Gender", ["Male", "Female"])
            c3, c4 = st.columns(2)
            academic_level = c3.selectbox(
                "Academic level", ["Undergraduate", "Graduate", "High School"]
            )
            country = c4.selectbox(
                "Country",
                TOP_COUNTRIES,
                help="Choose 'Other' if your country is not listed.",
            )

        with st.container(border=True):
            st.markdown(
                '<div class="card-header"><div class="card-title">Social media habits</div>'
                '<div class="card-sub">How you spend time on your phone</div></div>',
                unsafe_allow_html=True,
            )
            c5, c6 = st.columns(2)
            platform = c5.selectbox(
                "Most used platform", PLATFORMS, index=PLATFORMS.index("Instagram")
            )
            purpose = c6.selectbox(
                "Main purpose", ["Entertainment", "Education", "Networking", "News"]
            )
            usage_hours = hours_minutes_input("Daily usage", "usage", 5, 0)
            unlocks = st.number_input(
                "Phone unlocks per day", min_value=0, max_value=1000, value=170, step=5
            )

        with st.container(border=True):
            st.markdown(
                '<div class="card-header"><div class="card-title">Daily routine</div>'
                '<div class="card-sub">Enter each duration in hours and minutes</div></div>',
                unsafe_allow_html=True,
            )
            study_hours = hours_minutes_input("Study time", "study", 3, 0)
            activity_hours = hours_minutes_input("Physical activity", "activity", 1, 42)
            sleep_hours = hours_minutes_input("Sleep per night", "sleep", 6, 36)
            stress = st.select_slider(
                "Stress level",
                options=["Low", "Medium", "High", "Very High"],
                value="Medium",
            )

        submitted = st.form_submit_button(
            "Check my wellbeing score  →",
            type="primary",
            use_container_width=True,
        )

    if not submitted:
        return None

    return {
        "age": int(age),
        "gender": gender,
        "academic_level": academic_level,
        "platform": platform,
        "purpose": purpose,
        "usage_hours": float(usage_hours),
        "unlocks": int(unlocks),
        "study_hours": float(study_hours),
        "activity_hours": float(activity_hours),
        "sleep_hours": float(sleep_hours),
        "stress": stress,
        "country": country,
    }