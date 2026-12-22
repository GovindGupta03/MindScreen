import streamlit as st

from components.charts import build_impact_chart, render_day_balance, render_score_gauge
from utils.calculations import score_band
from utils.config import BAD, GOOD


def render_results(res: dict | None) -> None:
    st.markdown('<div class="section-kicker">02 / Your results</div>', unsafe_allow_html=True)
    st.markdown("### Your wellbeing score")

    if res is None:
        st.markdown(
            """
            <div class="result-empty">
                <div class="empty-icon">◈</div>
                <div class="empty-title">Your insights will appear here</div>
                <div class="empty-copy">
                    Fill in your details on the left and click
                    <strong>"Check my wellbeing score"</strong> to unlock your
                    score gauge, daily balance, and personalised tips.
                </div>
                <div class="empty-steps">
                    <span class="empty-step">1. Enter habits</span>
                    <span class="empty-step">2. See score gauge</span>
                    <span class="empty-step">3. Explore improvements</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="footer-note">MindScreen gives a quick educational estimate based on '
            'the details you enter.</div>',
            unsafe_allow_html=True,
        )
        return

    d = res["d"]
    score = res["score"]
    band, color, desc = score_band(score)

    st.markdown(render_score_gauge(score, band, color, desc), unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-pill">
                <div class="kpi-label">Sleep</div>
                <div class="kpi-val">{d['sleep_hours']:.1f} hrs</div>
            </div>
            <div class="kpi-pill">
                <div class="kpi-label">Social media</div>
                <div class="kpi-val">{d['usage_hours']:.1f} hrs</div>
            </div>
            <div class="kpi-pill">
                <div class="kpi-label">Unlocks</div>
                <div class="kpi-val">{d['unlocks']} / day</div>
            </div>
            <div class="kpi-pill">
                <div class="kpi-label">Stress</div>
                <div class="kpi-val">{d['stress']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(render_day_balance(d), unsafe_allow_html=True)

    if res["notes"]:
        with st.expander("A few entries look unusual", expanded=True):
            for note in res["notes"]:
                st.warning(note)

    tab_why, tab_improve = st.tabs(["◉  Score factors", "✦  Improvement ideas"])

    with tab_why:
        exp = res["explanation"]
        if not exp:
            st.info("Score factors are not available right now. Your score and tips are still shown.")
        else:
            st.markdown("#### What influenced this result?")
            st.caption("Green bars are helping your score. Red bars are pulling it down.")
            st.altair_chart(build_impact_chart(exp), use_container_width=True)
            st.markdown("#### Factor notes")
            for item in exp:
                edge = GOOD if item["Effect"] == "Raises score" else BAD
                st.markdown(
                    f'<div class="factor-card" style="--edge:{edge}">{item["message"]}</div>',
                    unsafe_allow_html=True,
                )

    with tab_improve:
        st.markdown("#### Small changes to consider")
        st.caption(
            "Each tip shows the estimated effect of changing one habit. "
            "These are estimates, not guarantees."
        )
        for recommendation in res["recs"]:
            badge = (
                f'<span class="rec-badge">+{recommendation["gain"]:.2f} pts</span>'
                if recommendation["gain"] >= 0.05
                else ""
            )
            st.markdown(
                f'<div class="rec-card"><div>{recommendation["message"]}</div>{badge}</div>',
                unsafe_allow_html=True,
            )

    st.markdown(
        '<div class="footer-note">MindScreen gives an educational estimate '
        'based on student survey data. It is not a medical '
        'diagnosis or a substitute for professional support. If you are '
        'struggling, consider speaking with a qualified counsellor, doctor '
        'or someone you trust.</div>',
        unsafe_allow_html=True,
    )