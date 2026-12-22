import altair as alt
import pandas as pd

from utils.config import BAD, GOOD, MID, PALETTE


def render_score_gauge(score: float, band: str, color: str, desc: str) -> str:
    pct = max(0.0, min(1.0, score / 10.0))
    radius = 60
    circumference = 2 * 3.14159 * radius
    offset = circumference * (1 - pct)
    return f"""
    <div class="score-hero" style="--band:{color}">
        <div class="gauge-wrap">
            <svg width="148" height="148" viewBox="0 0 148 148">
                <circle cx="74" cy="74" r="{radius}" fill="none"
                        stroke="{PALETTE['border']}" stroke-width="11" />
                <circle cx="74" cy="74" r="{radius}" fill="none"
                        stroke="{color}" stroke-width="11" stroke-linecap="round"
                        stroke-dasharray="{circumference:.2f}"
                        stroke-dashoffset="{offset:.2f}"
                        transform="rotate(-90 74 74)" />
            </svg>
            <div class="gauge-center">
                <div class="gauge-score">{score:.2f}</div>
                <div class="gauge-max">out of 10</div>
            </div>
        </div>
        <div class="score-meta">
            <div class="score-label">Predicted wellbeing score</div>
            <div class="score-band-pill">
                <span class="score-band-dot"></span>{band}
            </div>
            <div class="score-desc">{desc}</div>
        </div>
    </div>
    """


def render_day_balance(d: dict) -> str:
    sleep = d["sleep_hours"]
    study = d["study_hours"]
    social = d["usage_hours"]
    activity = d["activity_hours"]
    tracked = sleep + study + social + activity
    other = max(0.0, 24.0 - tracked)
    denom = max(24.0, tracked)

    segments = [
        ("Sleep", sleep, PALETTE["sleep"]),
        ("Study", study, PALETTE["study"]),
        ("Social media", social, PALETTE["social"]),
        ("Activity", activity, PALETTE["activity"]),
    ]
    if other > 0.05:
        segments.append(("Other", other, PALETTE["other"]))

    bar_html = "".join(
        f'<div style="width:{(val / denom) * 100:.1f}%;background:{col};" title="{lbl}: {val:.1f}h"></div>'
        for lbl, val, col in segments if val > 0
    )
    legend_html = "".join(
        f'<span class="legend-item"><span class="legend-dot" style="background:{col}"></span>{lbl} · {val:.1f}h</span>'
        for lbl, val, col in segments if val > 0
    )
    note = (
        f'<div style="color:{MID};font-size:.74rem;margin-top:.45rem;">'
        f'Total entered habits add up to {tracked:.1f} hrs (above 24 hrs).</div>'
        if tracked > 24.0 else ""
    )
    return f"""
    <div class="balance-card">
        <div class="balance-title">24-hour routine snapshot</div>
        <div class="balance-bar">{bar_html}</div>
        <div class="balance-legend">{legend_html}</div>
        {note}
    </div>
    """


def build_impact_chart(exp: list[dict]) -> alt.Chart:
    df = pd.DataFrame(exp)
    return (
        alt.Chart(df)
        .mark_bar(cornerRadiusEnd=6, height=20)
        .encode(
            y=alt.Y(
                "Factor:N",
                sort=None,
                title=None,
                axis=alt.Axis(
                    labelColor=PALETTE["text_soft"],
                    labelLimit=230,
                    labelFontSize=11,
                ),
            ),
            x=alt.X(
                "Impact:Q",
                title="Impact on score",
                axis=alt.Axis(
                    labelColor=PALETTE["muted"],
                    titleColor=PALETTE["muted"],
                    gridColor=PALETTE["border"],
                    domainColor=PALETTE["border_soft"],
                ),
            ),
            color=alt.Color(
                "Effect:N",
                legend=None,
                scale=alt.Scale(
                    domain=["Raises score", "Lowers score"],
                    range=[GOOD, BAD],
                ),
            ),
            tooltip=["Factor", "Effect", "Impact"],
        )
        .properties(
            height=44 * len(df) + 30,
            background="transparent",
        )
        .configure_view(strokeOpacity=0)
        .configure_axis(tickColor=PALETTE["border_soft"])
    )