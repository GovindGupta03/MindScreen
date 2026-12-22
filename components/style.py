from utils.config import PALETTE

_CSS = """
<style>
:root {
    color-scheme: dark;
    --ms-bg: __bg__;
    --ms-panel: __panel__;
    --ms-panel-2: __panel_2__;
    --ms-input: __input__;
    --ms-border: __border__;
    --ms-border-soft: __border_soft__;
    --ms-text: __text__;
    --ms-text-soft: __text_soft__;
    --ms-muted: __muted__;
    --ms-accent: __accent__;
    --ms-accent-hover: __accent_hover__;
    --ms-on-accent: __on_accent__;
    --ms-glow: __glow__;
}

.stApp {
    background:
        radial-gradient(ellipse 65% 42% at 10% -5%, var(--ms-glow), transparent 60%),
        radial-gradient(ellipse 50% 35% at 92% 8%, rgba(94, 224, 164, 0.08), transparent 60%),
        var(--ms-bg);
    color: var(--ms-text);
}
[data-testid="stHeader"] { background: transparent; }
.block-container {
    max-width: 1420px;
    padding: 1.8rem 2.2rem 2.8rem;
}
[data-testid="stVerticalBlock"] { gap: 0.9rem; }
h1, h2, h3, h4, p, label { color: var(--ms-text); }
h1 { letter-spacing: -1.5px; font-weight: 760; }
h2, h3 { letter-spacing: -0.35px; }
[data-testid="stCaptionContainer"], .muted { color: var(--ms-muted) !important; }
[data-testid="InputInstructions"] { display: none !important; }

/* Hero */
.hero {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 1.5rem;
    flex-wrap: wrap;
    padding: 1.25rem 0 1.5rem;
    border-bottom: 1px solid var(--ms-border);
    margin-bottom: 1.4rem;
}
.eyebrow {
    display: inline-flex;
    align-items: center;
    gap: .45rem;
    color: var(--ms-accent);
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: .68rem;
    font-weight: 750;
    margin-bottom: .6rem;
}
.eyebrow-dot {
    width: 7px;
    height: 7px;
    border-radius: 999px;
    background: var(--ms-accent);
    box-shadow: 0 0 10px var(--ms-accent);
}
.hero-title {
    font-size: clamp(2.15rem, 4vw, 3.1rem);
    line-height: 1.04;
    font-weight: 800;
    letter-spacing: -2px;
    color: var(--ms-text);
    margin: 0;
}
.hero-title span { color: var(--ms-accent); }
.hero-copy {
    color: var(--ms-muted);
    font-size: .98rem;
    max-width: 650px;
    line-height: 1.6;
    margin-top: .7rem;
}
.hero-badge {
    background: var(--ms-panel);
    border: 1px solid var(--ms-border-soft);
    color: var(--ms-text-soft);
    font-size: .78rem;
    padding: .5rem .9rem;
    border-radius: 999px;
    white-space: nowrap;
}

.section-kicker {
    color: var(--ms-accent);
    text-transform: uppercase;
    letter-spacing: 1.7px;
    font-size: .67rem;
    font-weight: 750;
    margin: .1rem 0 .2rem;
}

/* Native bordered containers styled as sleek cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--ms-panel);
    border: 1px solid var(--ms-border) !important;
    border-radius: 16px !important;
    padding: 1.15rem 1.25rem 1.2rem !important;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.2);
}
.card-header {
    margin-bottom: .35rem;
}
.card-title {
    color: var(--ms-text);
    font-size: 1rem;
    font-weight: 700;
    margin: 0;
}
.card-sub {
    color: var(--ms-muted);
    font-size: .8rem;
    margin-top: .15rem;
}

/* Inputs & Buttons */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
[data-testid="stNumberInput"] input {
    background: var(--ms-input) !important;
    border-color: var(--ms-border-soft) !important;
    border-radius: 10px !important;
}
[data-testid="stForm"] {
    background: transparent;
    border: 0;
    padding: 0;
}
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
    border-radius: 12px;
    min-height: 3rem;
    font-weight: 750;
    font-size: .95rem;
    border: 1px solid var(--ms-accent);
    background: linear-gradient(135deg, var(--ms-accent), #7d6bff);
    color: var(--ms-on-accent);
    transition: all .18s ease;
    box-shadow: 0 8px 24px var(--ms-glow);
}
div[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(135deg, var(--ms-accent-hover), var(--ms-accent));
    border-color: var(--ms-accent-hover);
    color: var(--ms-on-accent);
    transform: translateY(-1px);
    box-shadow: 0 10px 28px rgba(157, 142, 255, .3);
}

/* Score Card + Radial Gauge */
.score-hero {
    display: flex;
    align-items: center;
    gap: 1.5rem;
    flex-wrap: wrap;
    background:
        radial-gradient(circle at 0% 50%, color-mix(in srgb, var(--band) 14%, transparent), transparent 55%),
        var(--ms-panel-2);
    border: 1px solid var(--ms-border-soft);
    border-radius: 18px;
    padding: 1.35rem 1.5rem;
    margin-bottom: .9rem;
}
.gauge-wrap {
    position: relative;
    width: 148px;
    height: 148px;
    flex-shrink: 0;
}
.gauge-center {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}
.gauge-score {
    color: var(--band);
    font-size: 2.3rem;
    font-weight: 800;
    letter-spacing: -1.5px;
    line-height: 1;
}
.gauge-max {
    color: var(--ms-muted);
    font-size: .78rem;
    margin-top: .25rem;
}
.score-meta {
    flex: 1;
    min-width: 210px;
}
.score-label {
    color: var(--ms-muted);
    font-size: .7rem;
    font-weight: 750;
    text-transform: uppercase;
    letter-spacing: 1.6px;
}
.score-band-pill {
    display: inline-flex;
    align-items: center;
    gap: .4rem;
    margin-top: .5rem;
    border: 1px solid color-mix(in srgb, var(--band) 50%, transparent);
    background: color-mix(in srgb, var(--band) 14%, transparent);
    color: var(--band);
    border-radius: 999px;
    padding: .3rem .8rem;
    font-size: .82rem;
    font-weight: 700;
}
.score-band-dot {
    width: 7px;
    height: 7px;
    border-radius: 999px;
    background: var(--band);
}
.score-desc {
    color: var(--ms-text-soft);
    font-size: .88rem;
    line-height: 1.55;
    margin-top: .65rem;
}

/* Metric pills */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: .65rem;
    margin: .2rem 0 .9rem;
}
.kpi-pill {
    background: var(--ms-panel);
    border: 1px solid var(--ms-border);
    border-radius: 12px;
    padding: .72rem .85rem;
}
.kpi-label {
    color: var(--ms-muted);
    font-size: .7rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700;
}
.kpi-val {
    color: var(--ms-text);
    font-size: 1.05rem;
    font-weight: 750;
    margin-top: .22rem;
}

/* 24-hour breakdown bar */
.balance-card {
    background: var(--ms-panel);
    border: 1px solid var(--ms-border);
    border-radius: 14px;
    padding: 1rem 1.15rem;
    margin-bottom: .9rem;
}
.balance-title {
    color: var(--ms-text);
    font-size: .86rem;
    font-weight: 700;
    margin-bottom: .65rem;
}
.balance-bar {
    display: flex;
    width: 100%;
    height: 12px;
    border-radius: 999px;
    overflow: hidden;
    background: var(--ms-input);
    gap: 2px;
}
.balance-legend {
    display: flex;
    flex-wrap: wrap;
    gap: .85rem;
    margin-top: .65rem;
    font-size: .76rem;
    color: var(--ms-text-soft);
}
.legend-item {
    display: inline-flex;
    align-items: center;
    gap: .38rem;
}
.legend-dot {
    width: 8px;
    height: 8px;
    border-radius: 3px;
}

/* Empty State */
.result-empty {
    min-height: 360px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 2.2rem;
    background:
        radial-gradient(circle at 50% 45%, var(--ms-glow), transparent 55%),
        var(--ms-panel);
    border: 1px dashed var(--ms-border-soft);
    border-radius: 18px;
}
.empty-icon {
    width: 58px;
    height: 58px;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.7rem;
    margin-bottom: .9rem;
    color: var(--ms-accent);
    background: var(--ms-panel-2);
    border: 1px solid var(--ms-border-soft);
}
.empty-title { color: var(--ms-text); font-weight: 750; font-size: 1.12rem; }
.empty-copy {
    color: var(--ms-muted);
    max-width: 350px;
    font-size: .88rem;
    line-height: 1.6;
    margin-top: .35rem;
}
.empty-steps {
    display: flex;
    gap: .6rem;
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 1.1rem;
}
.empty-step {
    font-size: .74rem;
    color: var(--ms-text-soft);
    background: var(--ms-panel-2);
    border: 1px solid var(--ms-border);
    padding: .3rem .65rem;
    border-radius: 999px;
}

/* Factor & Recommendation Cards */
.factor-card {
    background: var(--ms-panel-2);
    border: 1px solid var(--ms-border);
    border-left: 3px solid var(--edge);
    border-radius: 11px;
    padding: .75rem .95rem;
    margin: .45rem 0;
    color: var(--ms-text-soft);
    font-size: .87rem;
    line-height: 1.5;
}
.rec-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: .8rem;
    background: var(--ms-panel-2);
    border: 1px solid var(--ms-border);
    border-left: 3px solid var(--ms-accent);
    border-radius: 12px;
    padding: .9rem 1rem;
    margin: .55rem 0;
    color: var(--ms-text-soft);
    line-height: 1.5;
    font-size: .89rem;
}
.rec-badge {
    flex-shrink: 0;
    font-size: .74rem;
    font-weight: 750;
    color: __good__;
    background: color-mix(in srgb, __good__ 13%, transparent);
    border: 1px solid color-mix(in srgb, __good__ 40%, transparent);
    padding: .22rem .58rem;
    border-radius: 999px;
    white-space: nowrap;
}

/* Tabs */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: .45rem;
    border-bottom: 1px solid var(--ms-border);
}
[data-testid="stTabs"] button[role="tab"] {
    border-radius: 10px 10px 0 0;
    color: var(--ms-muted);
    padding: .65rem 1rem;
    font-weight: 600;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: var(--ms-accent);
    border-bottom-color: var(--ms-accent);
}
[data-testid="stAlert"] { border-radius: 12px; }
hr { border-color: var(--ms-border) !important; }
.footer-note {
    color: var(--ms-muted);
    font-size: .77rem;
    line-height: 1.6;
    border-top: 1px solid var(--ms-border);
    padding-top: 1rem;
    margin-top: 1.6rem;
}

@media (max-width: 900px) {
    .block-container { padding: 1.1rem 1rem 2rem; }
    .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .hero { padding-top: .5rem; }
}
</style>
"""

CSS = _CSS
for _k, _v in PALETTE.items():
    CSS = CSS.replace(f"__{_k}__", _v)