import plotly.graph_objects as go
from dash import html, dcc

PLUM       = "#4C243B"
GRAY       = "#888888"
LIGHT_GRAY = "#AAAAAA"
WHITE      = "#FFFFFF"
FONT       = "Noto Sans, Inter, Arial, sans-serif"

BARS = [
    {
        "x":       1,
        "label":   "Private Sector AI",
        "value":   109,
        "display": "$109B",
        "color":   "#7A8F8F",
        "sub":     "Amazon · Microsoft · Meta ·<br>Google · one year of investment · 2024",
    },
    {
        "x":       3,
        "label":   "Defense AI",
        "value":   13.4,
        "display": "$13.4B",
        "color":   "#BBBBBB",
        "sub":     "autonomous weapons systems<br>& surveillance · FY2026 DoD request",
    },
    {
        "x":       4,
        "label":   "Civilian AI Research",
        "value":   3.3,
        "display": "$3.3B",
        "color":   "#947A7A",
        "sub":     "research & innovation across<br>federal agencies · FY2025",
    },
    {
        "x":       5,
        "label":   "Federal Childcare",
        "value":   21,
        "display": "$21B",
        "color":   "#7A7A8E",
        "sub":     "serving 16 million children<br>nationwide · FY2026",
    },
]

_X_RANGE = [0.0, 6.5]
_X_SPAN  = _X_RANGE[1] - _X_RANGE[0]


def _to_paper_x(data_x):
    return (data_x - _X_RANGE[0]) / _X_SPAN


def make_chart():
    fig = go.Figure()

    for bar in BARS:
        # Private sector bar clips the y-axis ceiling; label placed via annotation instead
        outside_text = [] if bar["x"] == 1 else [bar["display"]]
        fig.add_trace(go.Bar(
            x=[bar["x"]],
            y=[bar["value"]],
            marker=dict(color=bar["color"], cornerradius=3, line=dict(width=0)),
            text=outside_text,
            textposition="outside",
            textfont=dict(size=15, color=GRAY, family=FONT),
            width=0.55,
            showlegend=False,
            hovertemplate=f"<b>{bar['label']}</b><br>{bar['display']}<extra></extra>",
        ))

    # Thin dotted vertical line separating private sector from government
    fig.add_shape(
        type="line",
        xref="x", yref="paper",
        x0=2.0, x1=2.0,
        y0=0.02, y1=0.96,
        line=dict(color="#DDDDDD", width=1, dash="dot"),
    )

    annotations = []

    # Dollar label for private sector bar — inside bar since it clips the y ceiling
    annotations.append(dict(
        x=1, y=36,
        xref="x", yref="y",
        text="$109B",
        showarrow=False,
        font=dict(size=15, color=WHITE, family=FONT),
        align="center",
        xanchor="center",
        yanchor="top",
    ))

    # Subheadings below each bar
    for bar in BARS:
        annotations.append(dict(
            x=_to_paper_x(bar["x"]),
            y=-0.13,
            xref="paper",
            yref="paper",
            text=f"<i>{bar['sub']}</i>",
            showarrow=False,
            font=dict(size=13, color=GRAY, family=FONT),
            align="center",
            xanchor="center",
            yanchor="top",
        ))

    fig.update_layout(
        annotations=annotations,
        xaxis=dict(
            tickvals=[b["x"] for b in BARS],
            ticktext=[b["label"] for b in BARS],
            tickfont=dict(size=17, color="#333333", family=FONT),
            ticks="outside",
            ticklen=18,
            tickcolor="rgba(0,0,0,0)",
            showgrid=False,
            zeroline=False,
            showline=False,
            range=_X_RANGE,
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showline=False,
            showticklabels=False,
            range=[0, 40],
        ),
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        margin=dict(l=40, r=40, t=40, b=200),
        font=dict(family=FONT),
        showlegend=False,
        hoverlabel=dict(bgcolor="#1A1A1A", font_color=WHITE, font_size=12, bordercolor="#1A1A1A"),
    )

    return fig


layout = html.Div([
    html.H2(
        "A Nation's Priorities — By The Numbers",
        style={"fontSize": "32px", "fontWeight": "bold", "color": "#333333", "margin": "0"},
    ),

    dcc.Graph(
        id="priorities-chart",
        figure=make_chart(),
        config={"displayModeBar": False},
        style={"height": "750px"},
    ),

    html.Div([
        html.P(
            "These are not accounting figures. They are a statement of values.",
            style={
                "color":     PLUM,
                "fontSize":  "18px",
                "textAlign": "center",
                "padding":   "16px 80px 8px 80px",
                "margin":    "0",
            }
        ),
        html.P(
            "Sources: Stanford AI Index 2024 · DoD FY2026 Budget Request · "
            "NITRD FY2025 AI Supplement · Congressional Appropriations FY2026",
            style={
                "color":     LIGHT_GRAY,
                "fontSize":  "13px",
                "fontStyle": "italic",
                "textAlign": "center",
                "margin":    "0",
                "padding":   "0 0 8px 0",
            }
        ),
    ], style={
        "margin":          "-75px 0 0 0",
        "position":        "relative",
        "zIndex":          1,
        "backgroundColor": WHITE,
    }),

], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
