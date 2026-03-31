# theme.py  —  PitWall Analytics  ·  F1 Design System  (Light / White background)

# ── Core Palette ──────────────────────────────────────────────────────────────
F1_RED     = "#E8002D"
F1_BLACK   = "#0A0A0A"
F1_WHITE   = "#FFFFFF"
F1_SILVER  = "#6B6B6B"
F1_GOLD    = "#F5A800"
F1_GREY    = "#F4F4F4"       # light background for charts
F1_DGREY   = "#E8E8E8"       # slightly darker light bg

ACCENT_TEAL   = "#0EA5E9"
ACCENT_GREEN  = "#10B981"
ACCENT_AMBER  = "#F59E0B"
ACCENT_PURPLE = "#8B5CF6"

# Pastel palette (used for gradients / segment colours)
PASTEL_PINK   = "#FDA4AF"
PASTEL_PURPLE = "#C4B5FD"
PASTEL_BLUE   = "#BAE6FD"
PASTEL_TEAL   = "#5EEAD4"
PASTEL_GREEN  = "#86EFAC"
PASTEL_AMBER  = "#FDE68A"

# ── Semantic colour mappings ───────────────────────────────────────────────────
PLAN_COLORS = {
    "Pit Lane":     "#94A3B8",
    "Podium":       F1_RED,
    "Paddock Club": F1_GOLD,
}

CHANNEL_COLORS = {
    "Paid Ad":      F1_RED,
    "Organic":      ACCENT_GREEN,
    "Social Media": ACCENT_AMBER,
    "Referral":     ACCENT_TEAL,
}

NPS_COLORS = {
    "Promoter":  ACCENT_GREEN,
    "Passive":   ACCENT_AMBER,
    "Detractor": F1_RED,
}

CHURN_COLORS = {
    "Active":  ACCENT_GREEN,
    "Churned": F1_RED,
}

RISK_COLORS = {
    "Low Risk":    ACCENT_GREEN,
    "Medium Risk": ACCENT_AMBER,
    "High Risk":   F1_RED,
}

SEGMENT_COLORS = {
    "Champions": F1_GOLD,
    "Engaged":   PASTEL_TEAL,
    "At Risk":   PASTEL_AMBER,
    "Dormant":   PASTEL_PINK,
}


def hex_to_rgba(hex_color: str, alpha: float = 0.25) -> str:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


def base_layout(title: str = "", height: int = 400) -> dict:
    return dict(
        title=dict(
            text=title,
            font=dict(color="#111111", size=14, family="Arial Black, sans-serif"),
            x=0.01,
            pad=dict(b=4),
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#F9F9F9",
        font=dict(color="#333333", family="Arial, sans-serif", size=12),
        height=height,
        margin=dict(l=48, r=24, t=52, b=44),
        legend=dict(bgcolor="rgba(255,255,255,0.8)",
                    bordercolor="#E0E0E0", borderwidth=1,
                    font=dict(color="#333333", size=11)),
        xaxis=dict(gridcolor="#EBEBEB", linecolor="#CCCCCC", zerolinecolor="#CCCCCC",
                   tickfont=dict(color="#555555")),
        yaxis=dict(gridcolor="#EBEBEB", linecolor="#CCCCCC", zerolinecolor="#CCCCCC",
                   tickfont=dict(color="#555555")),
        hoverlabel=dict(bgcolor="#FFFFFF", bordercolor="#DDDDDD",
                        font=dict(color="#111111", size=12)),
    )


F1_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Titillium+Web:wght@300;400;600;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Titillium Web', Arial, sans-serif !important;
    background-color: #FFFFFF !important;
    color: #111111;
}
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
section.main, .main .block-container,
[data-testid="stTabsContent"] {
    background-color: #FFFFFF !important;
}
[data-testid="stSidebar"] {
    background-color: #F8F8F8 !important;
    border-right: 2px solid #E8002D;
}
[data-testid="stTabs"] > div:first-child { border-bottom: 2px solid #E0E0E0; }
[data-testid="stTabs"] button {
    font-family: 'Titillium Web', sans-serif !important;
    font-weight: 700 !important;
    font-size: 11px !important;
    letter-spacing: 1px !important;
    color: #999999 !important;
    padding: 10px 20px !important;
    border-bottom: 3px solid transparent !important;
    background: transparent !important;
    text-transform: uppercase;
}
[data-testid="stTabs"] button:hover { color: #555555 !important; }
[data-testid="stTabs"] button[aria-selected="true"] {
    color: #E8002D !important;
    border-bottom: 3px solid #E8002D !important;
}
[data-testid="stTabsContent"] { padding-top: 1.5rem; }
[data-testid="metric-container"] {
    background: #FFFFFF !important;
    border: 1px solid #E8E8E8 !important;
    border-top: 3px solid #E8002D !important;
    border-radius: 8px !important;
    padding: 16px 20px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06) !important;
}
[data-testid="metric-container"] label {
    color: #888888 !important;
    font-size: 10px !important;
    letter-spacing: 2.5px !important;
    text-transform: uppercase !important;
    font-weight: 700 !important;
}
[data-testid="stMetricValue"] {
    color: #111111 !important;
    font-size: 26px !important;
    font-weight: 900 !important;
}
[data-testid="stMetricDelta"] span { font-size: 11px !important; }
h1 { color: #E8002D !important; font-weight: 900 !important; letter-spacing: 3px !important; }
h2 { color: #111111 !important; font-weight: 700 !important;
     border-bottom: 1px solid #EEEEEE; padding-bottom: 8px; margin-top: 0.5rem; }
h3 { color: #555555 !important; font-weight: 600 !important; font-size: 0.85rem !important; }
hr { border-color: #EEEEEE !important; margin: 1.4rem 0 !important; }
[data-testid="stDataFrame"] { border: 1px solid #E8E8E8; border-radius: 6px; overflow: hidden; }
.insight-box {
    background: #FFF8F8;
    border-left: 4px solid #E8002D;
    border-radius: 0 6px 6px 0;
    padding: 14px 18px;
    margin: 8px 0 14px 0;
    font-size: 13px;
    line-height: 1.75;
    color: #333333;
}
.insight-box b { color: #E8002D; }
.rec-box {
    background: #F0FDF4;
    border-left: 4px solid #10B981;
    border-radius: 0 6px 6px 0;
    padding: 14px 18px;
    margin: 8px 0 14px 0;
    font-size: 13px;
    line-height: 1.75;
    color: #333333;
}
.rec-box b { color: #059669; }
.warn-box {
    background: #FFFBEB;
    border-left: 4px solid #F59E0B;
    border-radius: 0 6px 6px 0;
    padding: 14px 18px;
    margin: 8px 0 14px 0;
    font-size: 13px;
    line-height: 1.75;
    color: #333333;
}
.warn-box b { color: #D97706; }
.section-label {
    font-size: 9px;
    letter-spacing: 3.5px;
    text-transform: uppercase;
    color: #E8002D;
    font-weight: 700;
    margin-bottom: 6px;
    font-family: 'Titillium Web', sans-serif;
}
#MainMenu, footer, [data-testid="stToolbar"] { visibility: hidden; }
[data-testid="stHeader"] { background-color: #FFFFFF !important; }
</style>
"""


def section_label(text: str) -> str:
    return f'<div class="section-label">{text}</div>'

def insight_box(html: str) -> str:
    return f'<div class="insight-box">{html}</div>'

def rec_box(html: str) -> str:
    return f'<div class="rec-box">{html}</div>'

def warn_box(html: str) -> str:
    return f'<div class="warn-box">{html}</div>'
