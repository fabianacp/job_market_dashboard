import pandas as pd
import plotly.graph_objects as go
from dash import html, dcc
import dash_bootstrap_components as dbc

PLUM  = "#4C243B"
GRAY  = "#888888"
LIGHT_GRAY = "#AAAAAA"
WHITE = "#FFFFFF"
FONT  = "Noto Sans, Inter, Arial, sans-serif"

try:
    df = pd.read_csv("data/interventions_analysis.csv")
    df = df.sort_values("Impact_Pct", ascending=True)  # ascending → longest bar at top in horizontal chart
    df = df.reset_index(drop=True)
except FileNotFoundError:
    df = pd.DataFrame()


def hex_to_rgba(hex_color, alpha):
    """Convert #RRGGBB to rgba(r,g,b,alpha) string."""
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


def make_bar_chart():
    if df.empty:
        return go.Figure()

    # Top 3 bars (visually) = last 3 rows in ascending-sorted df = highest impact values.
    # Keep those fully opaque; all others get 0.2 alpha.
    n = len(df)
    colors = []
    for i, row in df.iterrows():
        if i >= n - 3:          # last 3 rows = top 3 bars on chart
            colors.append(row["Colour_Hex"])
        else:
            colors.append(hex_to_rgba(row["Colour_Hex"], 0.3))

    fig = go.Figure(go.Bar(
        x=df["Impact_Pct"],
        y=df["Intervention"],
        orientation="h",
        marker=dict(
            color=colors,
            line=dict(width=0),
        ),
        text=[f"+{v}%" for v in df["Impact_Pct"]],
        textposition="outside",
        textfont=dict(size=15, color=GRAY, family=FONT),
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Improvement: +%{x}%<br>"
            "<extra></extra>"
        ),
        customdata=df[["Source", "Notes"]].values,
    ))

    fig.update_traces(
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Improvement: +%{x}%<br>"
            "Source: %{customdata[0]}<br>"
            "%{customdata[1]}<extra></extra>"
        ),
        marker_cornerradius=4,
    )

    fig.update_layout(
        xaxis=dict(
            title="Improvement in Employment Outcome (%)",
            range=[0, 105],
            dtick=10,
            tick0=0,
            showgrid=False,
            showticklabels=False,
            title_font=dict(size=17, color=GRAY),
        ),
        yaxis=dict(
            title=None,
            tickfont=dict(size=17, color="#333333", family=FONT),
            ticks="outside",
            ticklen=8,                      # 8px ≈ 2mm gap between label and bar
            tickcolor="rgba(0,0,0,0)",      # transparent tick mark — space without line
        ),
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        margin=dict(l=268, r=60, t=20, b=60),
        font=dict(family=FONT),
        bargap=0.3,
        showlegend=False,
        hoverlabel=dict(bgcolor="#1A1A1A", font_color=WHITE, font_size=12, bordercolor="#1A1A1A"),
    )
    return fig


layout = html.Div([
    html.H2("The Evidence — What Actually Changes Outcomes",
            style={"fontSize": "36px", "fontWeight": "bold", "color": "#333333", "margin": "0"}),
    html.P(
        "Not all paths out of underemployment are equal. Here is what the data says actually works.",
        style={"fontSize": "17px", "color": GRAY, "margin": "8px 0 32px 0"},
    ),

    dcc.Graph(
        id="interventions-chart",
        figure=make_bar_chart(),
        config={"displayModeBar": False},
        style={"height": "500px"},
    ),

    # Closing statement
    html.P(
        "The data is clear. The single most impactful intervention is access to a paid internship. "
        "The single biggest barrier to that access is family income.",
        style={
            "color":       PLUM,
            "fontSize":    "20px",
            "textAlign":   "center",
            "padding":     "40px 80px 12px 80px",
            "fontStyle":   "normal",
            "margin":      "0",
        }
    ),

    html.P(
        "Impact figures represent published research findings on average employment outcome improvements. "
        "Individual results vary significantly. "
        "Sources: NACE 2023, Burning Glass Institute 2024, Federal Reserve Bank of New York 2024.",
        className="methodology-note",
        style={"paddingTop": "4px"},
    ),
], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
