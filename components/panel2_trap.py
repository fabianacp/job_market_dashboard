import pandas as pd
import plotly.graph_objects as go
from dash import html, dcc
import dash_bootstrap_components as dbc

PLUM          = "#4C243B"
NAVY          = "#1A2A4C"
STEEL_BLUE    = "#6B9EC4"   # underemployed line — clearly distinct from plum
GRAY          = "#888888"
LIGHT_GRAY    = "#AAAAAA"
BLUSH         = "#F5ECF0"
WHITE         = "#FFFFFF"
FONT          = "Noto Sans, Inter, Arial, sans-serif"

try:
    df = pd.read_csv("data/career_trajectories.csv")
except FileNotFoundError:
    df = pd.DataFrame()


def _b(text):
    """Inline bold span at +4px."""
    return html.Span(text, style={"fontSize": "20px", "fontWeight": "bold", "color": GRAY})


def stat_block(number, subtitle, color=PLUM):
    return html.Div([
        html.P(number,   style={"fontSize": "72px", "color": color, "fontWeight": "bold",
                                "margin": "0", "textAlign": "center"}),
        html.P(subtitle, style={"fontSize": "16px", "color": GRAY, "margin": "0",
                                "textAlign": "center", "maxWidth": "220px", "marginLeft": "auto",
                                "marginRight": "auto", "lineHeight": "1.6"}),
    ], style={"padding": "20px"})


def make_trajectory_chart():
    if df.empty:
        return go.Figure()

    emp = df[df["Track"] == "Correctly_Employed"].sort_values("Year")
    une = df[df["Track"] == "Underemployed"].sort_values("Year")

    years      = emp["Year"].tolist()
    emp_earn   = emp["Cumulative_Earnings"].tolist()
    une_earn   = une["Cumulative_Earnings"].tolist()

    fig = go.Figure()

    # Shaded fill between lines — very light blush tint
    fig.add_trace(go.Scatter(
        x=years + years[::-1],
        y=emp_earn + une_earn[::-1],
        fill="toself",
        fillcolor="rgba(107,158,196,0.1)",
        line=dict(color="rgba(0,0,0,0)"),
        showlegend=False,
        hoverinfo="skip",
    ))

    # Underemployed line — steel blue for clear contrast against plum
    fig.add_trace(go.Scatter(
        x=years, y=une_earn,
        mode="lines",
        name="Started Underemployed",
        line=dict(color=STEEL_BLUE, width=2.5),
        hovertemplate="Year %{x}<br>Underemployed: $%{y:,.0f}<extra></extra>",
    ))

    # Correctly employed line
    fig.add_trace(go.Scatter(
        x=years, y=emp_earn,
        mode="lines",
        name="Started in College-Level Job",
        line=dict(color=PLUM, width=2.5),
        hovertemplate="Year %{x}<br>Employed: $%{y:,.0f}<extra></extra>",
    ))

    # Gap annotations — (year, label, color, bold, xshift_px, yshift_px)
    gap_data = df.dropna(subset=["Gap"]).groupby("Year")["Gap"].first()
    annotations = [
        (5,  f"${gap_data.get(5,  75500):,.0f} gap",  GRAY, True, -10, -36),
        (10, f"${gap_data.get(10, 225000):,.0f} gap", GRAY, True,  45, -47),  # +4mm right
        (20, f"${gap_data.get(20, 889000):,.0f} gap", PLUM, True, -10, -18),
    ]
    shapes = []
    for yr, label, color, bold, xshift_px, yshift_px in annotations:
        emp_y = emp[emp["Year"] == yr]["Cumulative_Earnings"].values
        une_y = une[une["Year"] == yr]["Cumulative_Earnings"].values
        if len(emp_y) and len(une_y):
            mid_y = (emp_y[0] + une_y[0]) / 2
            shapes.append(dict(
                type="line", x0=yr, x1=yr, y0=une_y[0], y1=emp_y[0],
                line=dict(color=color, width=1, dash="dash"),
            ))
            fig.add_annotation(
                x=yr, y=mid_y, text=label,
                showarrow=False,
                font=dict(size=17, color=color, family=FONT, weight="bold"),
                xanchor="right", xshift=xshift_px,
                yshift=yshift_px,
            )

    fig.update_layout(
        shapes=shapes,
        xaxis=dict(title="Years After Graduation", range=[0, 20],
                   tickvals=[0, 5, 10, 15, 20], showgrid=False,
                   linecolor="#DDDDDD", title_font=dict(size=15, color=GRAY),
                   tickfont=dict(size=13, color=GRAY)),
        yaxis=dict(title="Cumulative Earnings ($)", showgrid=False,
                   tickformat="$,.0f", linecolor="#DDDDDD",
                   title_font=dict(size=15, color=GRAY),
                   tickfont=dict(size=13, color=GRAY)),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
                    font=dict(size=14, color=GRAY)),
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        margin=dict(l=60, r=40, t=40, b=60),
        font=dict(family=FONT),
        hoverlabel=dict(bgcolor="#1A1A1A", font_color=WHITE, font_size=12, bordercolor="#1A1A1A"),
    )
    return fig


layout = html.Div([
    # Four shocking statistics
    dbc.Row([
        dbc.Col(stat_block("43%", [
            "of ", _b("college graduates"),
            " start their career ", _b("underemployed"),
        ], PLUM), width=3),
        dbc.Col(stat_block("5×", [
            "more likely to still be ", _b("underemployed"),
            " after ", _b("5"), " ", _b("years"),
        ], PLUM), width=3),
        dbc.Col(stat_block("74%", [
            "still ", _b("underemployed"),
            " at the ", _b("10 year"), " mark",
        ], NAVY), width=3),
        dbc.Col(stat_block("$889,000", [
            "estimated ", _b("lifetime earnings lost"),
        ], NAVY), width=3),
    ]),
    # Animated career trajectory chart
    dcc.Graph(
        id="trajectory-chart",
        figure=make_trajectory_chart(),
        config={"displayModeBar": False},
        style={"height": "450px", "marginTop": "24px"},
    ),
    # Methodology note
    html.P(
        "Career trajectory model based on BLS Occupational Employment Statistics median wages, "
        "BLS Employment Cost Index raise rates, and NY Fed college labor market data. "
        "The $10,000 starting salary gap and 5× persistence multiplier are published findings "
        "from the Federal Reserve Bank of New York (2024) and Burning Glass Institute research.",
        style={"fontSize": "13px", "color": "#AAAAAA", "textAlign": "center",
               "padding": "16px 0 0 0", "fontFamily": FONT},
    ),
], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
