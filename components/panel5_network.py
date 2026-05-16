import pandas as pd
import plotly.graph_objects as go
import numpy as np
from dash import html, dcc
import dash_bootstrap_components as dbc

PLUM       = "#4C243B"
NAVY       = "#1A2A4C"
GRAY       = "#888888"
LIGHT_GRAY = "#AAAAAA"
WHITE      = "#FFFFFF"
FONT       = "Noto Sans, Inter, Arial, sans-serif"

try:
    df = pd.read_csv("data/social_capital_analysis.csv")
except FileNotFoundError:
    df = pd.DataFrame()

GROUP_COLORS = {
    # White
    "White — Continuing Generation":    "#4C243B",
    "White — First Generation":         "#B07090",
    # Asian subgroups (national origin)
    "Chinese American":                 "#7B6EA8",
    "Korean American":                  "#4A7C8E",
    "Indian American":                  "#C9B8E8",
    "Vietnamese American":              "#7A8E6A",
    "Filipino American":                "#8E6A4A",
    # Hispanic
    "Hispanic — Continuing Generation": "#7A3A00",
    "Hispanic — First Generation":      "#D4882A",
    # Black
    "Black — Continuing Generation":    "#1A5C3A",
    "Black — First Generation":         "#55A870",
}


def make_scatter():
    if df.empty:
        return go.Figure()

    x = df["Social_Capital_Index"].values
    y = df["Employment_Probability"].values
    m, b = np.polyfit(x, y, 1)
    x_line = np.array([x.min(), x.max()])
    y_line = m * x_line + b

    fig = go.Figure()

    # Dashed OLS trendline — behind the dots
    fig.add_trace(go.Scatter(
        x=x_line.tolist(), y=y_line.tolist(),
        mode="lines",
        line=dict(color=LIGHT_GRAY, width=1.5, dash="dash"),
        showlegend=False,
        hoverinfo="skip",
    ))

    # One trace per demographic group — distinct colour per group
    for _, row in df.iterrows():
        group = row["Demographic_Group"]
        color = GROUP_COLORS.get(group, GRAY)

        fig.add_trace(go.Scatter(
            x=[row["Social_Capital_Index"]],
            y=[row["Employment_Probability"]],
            mode="markers",
            name=group,
            marker=dict(
                size=12,
                color=color,
                opacity=0.90,
                line=dict(width=1, color="white"),
            ),
            customdata=[[
                group,
                row["Parental_Education_Pct"],
                row["Internship_Access_Pct"],
                row["Metro_Opportunity_Score"],
                row["Sample_Size"],
            ]],
            hovertemplate=(
                "<b>%{customdata[0]}</b><br><br>"
                "Social Capital Index: %{x:.1f}<br>"
                "Employment probability: %{y:.1f}%<br>"
                "Sample size: %{customdata[4]:,}<br><br>"
                "Parental education: %{customdata[1]:.1f}%<br>"
                "Internship access: %{customdata[2]:.1f}%<br>"
                "Metro opportunity: %{customdata[3]:.1f}"
                "<extra></extra>"
            ),
            showlegend=True,
        ))

    fig.update_layout(
        xaxis=dict(
            title="Social Capital Index (0 = lowest access · 100 = highest)",
            range=[-5, 105],
            tickvals=[0, 25, 50, 75, 100],
            gridcolor="#EEEEEE",
            title_font=dict(size=15, color=GRAY),
            tickfont=dict(size=13, color=GRAY),
        ),
        yaxis=dict(
            title="Probability of Starting in College-Level Job (%)",
            range=[30, 95],
            tickvals=[0, 25, 50, 75, 100],
            gridcolor="#EEEEEE",
            title_font=dict(size=15, color=GRAY),
            tickfont=dict(size=13, color=GRAY),
        ),
        showlegend=False,
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        margin=dict(l=60, r=40, t=40, b=60),
        font=dict(family=FONT),
        hoverlabel=dict(bgcolor="#1A1A1A", font_color=WHITE, font_size=12, bordercolor="#1A1A1A"),
    )
    return fig


ETHNICITY_LEGEND = [
    {
        "name":       "White",
        "continuing": "#4C243B",
        "first":      "#B07090",
    },
    {
        "name":   "Asian American",
        "type":   "asian",
        "subgroups": [
            {"label": "Chinese",    "color": "#7B6EA8"},
            {"label": "Korean",     "color": "#4A7C8E"},
            {"label": "Indian",     "color": "#C9B8E8"},
            {"label": "Vietnamese", "color": "#7A8E6A"},
            {"label": "Filipino",   "color": "#8E6A4A"},
        ],
    },
    {
        "name":       "Hispanic",
        "continuing": "#7A3A00",
        "first":      "#D4882A",
    },
    {
        "name":       "Black",
        "continuing": "#1A5C3A",
        "first":      "#55A870",
    },
]


def dot(color):
    return html.Span(style={
        "display":       "inline-block",
        "width":         "14px",
        "height":        "14px",
        "borderRadius":  "50%",
        "backgroundColor": color,
        "flexShrink":    "0",
    })


def legend_box(entry):
    return html.Div([
        # Ethnicity name
        html.P(
            entry["name"],
            style={
                "fontSize":   "16px",
                "fontWeight": "bold",
                "color":      "#333333",
                "margin":     "0 0 14px 0",
                "textAlign":  "center",
            }
        ),
        # Two dots + labels
        html.Div([
            # Continuing Generation
            html.Div([
                dot(entry["continuing"]),
                html.Span(
                    "Continuing Gen.",
                    style={"fontSize": "12px", "color": GRAY,
                           "marginTop": "6px", "display": "block",
                           "textAlign": "center"},
                ),
            ], style={"display": "flex", "flexDirection": "column",
                      "alignItems": "center", "marginRight": "20px"}),
            # First Generation
            html.Div([
                dot(entry["first"]),
                html.Span(
                    "First Gen.",
                    style={"fontSize": "12px", "color": GRAY,
                           "marginTop": "6px", "display": "block",
                           "textAlign": "center"},
                ),
            ], style={"display": "flex", "flexDirection": "column",
                      "alignItems": "center"}),
        ], style={"display": "flex", "flexDirection": "row",
                  "justifyContent": "center", "alignItems": "flex-start"}),
    ], style={
        "backgroundColor": WHITE,
        "border":          "1px solid #F0F0F0",
        "borderRadius":    "8px",
        "padding":         "20px 28px",
        "flex":            "1",
        "margin":          "0 10px",
        "minWidth":        "0",
    })


def asian_legend_box(entry):
    """Wider box with 5 national-origin dots in a single row."""
    subgroup_items = []
    for sg in entry["subgroups"]:
        subgroup_items.append(
            html.Div([
                dot(sg["color"]),
                html.Span(
                    sg["label"],
                    style={"fontSize": "12px", "color": GRAY,
                           "marginTop": "6px", "display": "block",
                           "textAlign": "center"},
                ),
            ], style={"display": "flex", "flexDirection": "column",
                      "alignItems": "center", "margin": "0 10px"})
        )

    return html.Div([
        html.P(
            entry["name"],
            style={
                "fontSize":   "16px",
                "fontWeight": "bold",
                "color":      "#333333",
                "margin":     "0 0 14px 0",
                "textAlign":  "center",
            }
        ),
        html.Div(
            subgroup_items,
            style={"display": "flex", "flexDirection": "row",
                   "justifyContent": "center", "alignItems": "flex-start"},
        ),
    ], style={
        "backgroundColor": WHITE,
        "border":          "1px solid #F0F0F0",
        "borderRadius":    "8px",
        "padding":         "20px 28px",
        "flex":            "2",        # twice as wide as the other three
        "margin":          "0 10px",
        "minWidth":        "0",
    })


def render_legend_box(entry):
    if entry.get("type") == "asian":
        return asian_legend_box(entry)
    return legend_box(entry)


layout = html.Div([
    html.H2("The Invisible Variable",
            style={"fontSize": "32px", "fontWeight": "bold", "color": "#333333", "margin": "0"}),
    html.P(
        "Social capital — who you know — predicts career outcomes more reliably than "
        "GPA, major or university prestige.",
        style={"fontSize": "18px", "color": GRAY, "margin": "12px 0 32px 0", "lineHeight": "1.5"},
    ),

    # Shocking stat
    html.Div([
        html.P("30%", style={"fontSize": "72px", "fontWeight": "bold", "color": PLUM,
                              "margin": "0", "textAlign": "center"}),
        html.P([
            "more likely to take an ",
            html.Span("unpaid internship",
                      style={"fontSize": "22px", "fontWeight": "bold", "color": GRAY}),
            " if your ",
            html.Span("parents attended college",
                      style={"fontSize": "22px", "fontWeight": "bold", "color": GRAY}),
            " — the hidden door to professional networks",
        ], style={
            "fontSize":   "17px",
            "color":      GRAY,
            "textAlign":  "center",
            "whiteSpace": "nowrap",
            "margin":     "10px auto 36px auto",
            "lineHeight": "1.6",
        }),
    ]),

    dcc.Graph(
        id="scatter-plot",
        figure=make_scatter(),
        config={"displayModeBar": False},
        style={"height": "450px"},
    ),

    # Custom 4-box ethnicity legend
    html.Div(
        [render_legend_box(e) for e in ETHNICITY_LEGEND],
        style={
            "display":        "flex",
            "flexDirection":  "row",
            "justifyContent": "space-between",
            "alignItems":     "stretch",
            "margin":         "28px 0 0 0",
        }
    ),

    html.P(
        "The Social Capital Index is a composite measure constructed from four independently "
        "published sources. Weights reflect editorial judgement informed by published research — "
        "not a single published formula. Theoretical framework: Bourdieu (1986) "
        "\"The Forms of Capital.\"",
        className="methodology-note",
    ),
], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
