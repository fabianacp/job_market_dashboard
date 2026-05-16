import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dash import html, dcc

PLUM       = "#4C243B"
NAVY       = "#1A2A4C"
GRAY       = "#888888"
LIGHT_GRAY = "#AAAAAA"
WHITE      = "#FFFFFF"
FONT       = "Noto Sans, Inter, Arial, sans-serif"

# BLS Occupational Outlook Handbook 2024-2034 — hardcoded
INDUSTRIES = [
    {
        "name":    "Nursing",
        "label":   "Nursing /\nHealthcare",
        "color":   "#A67C85",
        "openings": 195000,
        "growth":  6.0,
        "salary":  93600,
        "note":    "all entry-level RN roles",
    },
    {
        "name":    "Teaching",
        "label":   "Teaching",
        "color":   "#4A7C8E",
        "openings": 114000,
        "growth":  7.0,
        "salary":  83980,
        "note":    "postsecondary / college only · K-12 is declining",
    },
    {
        "name":    "Technology",
        "label":   "Technology\n(AI / ML)",
        "color":   "#6B4C6B",
        "openings": 186000,
        "growth":  8.4,
        "salary":  130000,
        "note":    "AI and ML roles only · general CS entry-level down 71%",
    },
]

SHORT_LABELS = [ind["name"] for ind in INDUSTRIES]


def make_chart():
    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=["Annual Job Openings", "Projected Growth (%)", "Median Salary ($)"],
        horizontal_spacing=0.08,
    )

    for ind in INDUSTRIES:
        color = ind["color"]

        # Col 1 — Annual openings
        fig.add_trace(go.Bar(
            x=[ind["name"]],
            y=[ind["openings"]],
            name=ind["name"],
            marker=dict(color=color, cornerradius=3),
            text=[f"{ind['openings']:,}"],
            textposition="outside",
            textfont=dict(size=13, color=GRAY, family=FONT),
            showlegend=False,
        ), row=1, col=1)

        # Col 2 — Projected growth
        fig.add_trace(go.Bar(
            x=[ind["name"]],
            y=[ind["growth"]],
            name=ind["name"],
            marker=dict(color=color, cornerradius=3),
            text=[f"{ind['growth']}%"],
            textposition="outside",
            textfont=dict(size=13, color=GRAY, family=FONT),
            showlegend=False,
        ), row=1, col=2)

        # Col 3 — Median salary
        fig.add_trace(go.Bar(
            x=[ind["name"]],
            y=[ind["salary"]],
            name=ind["name"],
            marker=dict(color=color, cornerradius=3),
            text=[f"${ind['salary']:,}"],
            textposition="outside",
            textfont=dict(size=13, color=GRAY, family=FONT),
            showlegend=False,
        ), row=1, col=3)

    axis_style = dict(
        showgrid=False,
        zeroline=False,
        showline=False,
        showticklabels=False,
    )

    fig.update_layout(
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        margin=dict(l=20, r=20, t=48, b=20),
        font=dict(family=FONT),
        bargap=0.35,
        bargroupgap=0.1,
        hoverlabel=dict(bgcolor="#1A1A1A", font_color=WHITE, font_size=12, bordercolor="#1A1A1A"),
        annotations=[a.update(font=dict(size=15, color="#333333", family=FONT)) or a
                     for a in fig.layout.annotations],
    )

    # Clean axes — no numbers, no gridlines; industry names on x
    for col in [1, 2, 3]:
        fig.update_xaxes(
            showticklabels=False,
            showgrid=False, zeroline=False, showline=False,
            row=1, col=col,
        )
        fig.update_yaxes(
            **axis_style,
            row=1, col=col,
        )

    return fig


def legend_box(ind):
    return html.Div([
        html.Div(style={
            "width":           "14px",
            "height":          "14px",
            "borderRadius":    "3px",
            "backgroundColor": ind["color"],
            "marginBottom":    "8px",
            "marginLeft":      "auto",
            "marginRight":     "auto",
        }),
        html.P(
            ind["name"],
            style={"fontSize": "16px", "fontWeight": "bold", "color": "#333333",
                   "margin": "0 0 4px 0", "textAlign": "center"},
        ),
        html.P(
            ind["note"],
            style={"fontSize": "13px", "color": GRAY, "fontStyle": "italic",
                   "margin": "0", "textAlign": "center", "lineHeight": "1.4"},
        ),
    ], style={
        "flex":            "1",
        "margin":          "0 12px",
        "padding":         "16px 12px",
        "backgroundColor": WHITE,
        "border":          "1px solid #F0F0F0",
        "borderRadius":    "8px",
    })


layout = html.Div([
    html.H2("Where the Doors Are Actually Open",
            style={"fontSize": "32px", "fontWeight": "bold", "color": "#333333", "margin": "0"}),
    html.P(
        "Three industries with growing demand, rising salaries and genuine entry-level opportunity.",
        style={"fontSize": "16px", "color": GRAY, "margin": "10px 0 32px 0"},
    ),

    dcc.Graph(
        id="doors-chart",
        figure=make_chart(),
        config={"displayModeBar": False},
        style={"height": "420px"},
    ),

    # Custom legend with subheadings
    html.Div(
        [legend_box(ind) for ind in INDUSTRIES],
        style={
            "display":        "flex",
            "flexDirection":  "row",
            "justifyContent": "space-between",
            "margin":         "24px 0 0 0",
        }
    ),

    # Closing statement
    html.P(
        "The most in-demand jobs require something AI cannot replicate — "
        "human presence, human judgement and human compassion.",
        style={
            "color":       PLUM,
            "fontSize":    "18px",
            "textAlign":   "center",
            "padding":     "36px 80px 16px 80px",
            "margin":      "0",
            "lineHeight":  "1.6",
        }
    ),

    # Data source note
    html.P(
        "Source: BLS Occupational Outlook Handbook 2024–2034. "
        "Technology figures represent AI/ML occupations only.",
        style={
            "color":      LIGHT_GRAY,
            "fontSize":   "12px",
            "fontStyle":  "italic",
            "textAlign":  "center",
            "margin":     "0",
            "padding":    "0 0 8px 0",
        }
    ),

], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
