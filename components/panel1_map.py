import pandas as pd
import plotly.express as px
from dash import html, dcc
import dash_bootstrap_components as dbc

PLUM  = "#4C243B"
NAVY  = "#1A2A4C"
GRAY  = "#888888"
WHITE = "#FFFFFF"
FONT  = "Noto Sans, Inter, Arial, sans-serif"

U3_COLORS = ["#F5ECF0", "#4C243B"]
U6_COLORS = ["#ECF0F5", "#1A2A4C"]

try:
    df = pd.read_csv("data/analysis_state_unemployment.csv")
except FileNotFoundError:
    df = pd.DataFrame({
        "State_Code": ["CA", "TX", "NY"],
        "State_Name": ["California", "Texas", "New York"],
        "Unemployment_Rate": [5.0, 4.0, 4.5],
        "Underemployment_Rate": [9.0, 7.5, 8.5],
    })


def make_choropleth(rate_col, color_scale):
    # Fixed range_color so U-3 (low) and U-6 (high) look visibly different —
    # without this Plotly auto-scales each map to its own range, making them look identical.
    range_color = [0, 15] if rate_col == "Underemployment_Rate" else [0, 8]

    fig = px.choropleth(
        df,
        locations="State_Code",
        locationmode="USA-states",
        color=rate_col,
        scope="usa",
        color_continuous_scale=color_scale,
        range_color=range_color,
        hover_name="State_Name",
        hover_data={rate_col: ":.1f", "State_Code": False},
    )
    fig.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>%{z:.1f}%<extra></extra>",
        marker_line_width=0,
    )
    fig.update_layout(
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        geo=dict(
            showcoastlines=False,
            showland=True,
            landcolor=WHITE,
            showframe=False,
            bgcolor=WHITE,
            showlakes=False,
            lakecolor=WHITE,
            showrivers=False,
            subunitwidth=0,
            # Fully static — no zoom or scroll
            projection_type="albers usa",
        ),
        coloraxis_showscale=False,
        margin=dict(l=0, r=0, t=0, b=0),
        hoverlabel=dict(
            bgcolor="#1A1A1A",
            font_color=WHITE,
            font_size=12,
            font_family=FONT,
            bordercolor="#1A1A1A",
        ),
        dragmode=False,
    )
    return fig


def gradient_div(top_color, bottom_color):
    return html.Div([
        html.P("High", style={"fontSize": "11px", "color": GRAY, "margin": "0", "textAlign": "center"}),
        html.Div(style={
            "background":   f"linear-gradient(to bottom, {top_color}, {bottom_color})",
            "width":        "20px",
            "height":       "200px",
            "borderRadius": "4px",
            "margin":       "8px auto",
        }),
        html.P("Low", style={"fontSize": "11px", "color": GRAY, "margin": "0", "textAlign": "center"}),
    ], style={"display": "flex", "flexDirection": "column", "alignItems": "center", "paddingTop": "40px"})


layout = html.Div([
    # Auto-alternating interval — fires every 4 seconds
    dcc.Interval(id="map-cycle-interval", interval=4000, n_intervals=0),
    # Counter count-up interval — 50ms × 120 = 6s
    dcc.Interval(id="counter-interval", interval=50, max_intervals=120, n_intervals=0),
    # Store which state we're in (0 = U3, 1 = U6)
    dcc.Store(id="map-state", data=0),

    # Counter display
    html.Div([
        html.H2(id="counter-display", children="0",
                style={
                    "fontSize": "72px", "fontWeight": "bold", "color": PLUM,
                    "textAlign": "center", "margin": "0",
                    "transition": "opacity 0.8s ease",
                }),
        html.P(id="counter-subtitle",
               children="Americans currently unemployed",
               style={
                   "fontSize": "21px", "color": GRAY,
                   "textAlign": "center", "margin": "8px 0 32px 0",
                   "transition": "opacity 0.8s ease",
               }),
    ]),

    # Map + gradient legend row
    dbc.Row([
        dbc.Col(
            dcc.Graph(
                id="choropleth-map",
                figure=make_choropleth("Unemployment_Rate", U3_COLORS),
                config={"displayModeBar": False, "scrollZoom": False, "doubleClick": False},
                style={"height": "400px"},
            ),
            width=10,
        ),
        dbc.Col(
            html.Div(id="gradient-legend", children=gradient_div(PLUM, "#F5ECF0")),
            width=2,
        ),
    ], align="center"),

    # Two-swatch colour legend — always visible, explains both map states
    html.Div([
        # Swatch 1 — burgundy = unemployment
        html.Div([
            html.Div(style={
                "width":        "28px",
                "height":       "16px",
                "background":   f"linear-gradient(to right, #F5ECF0, {PLUM})",
                "borderRadius": "3px",
                "flexShrink":   "0",
            }),
            html.Span(
                "Unemployment — official U-3 rate",
                style={"fontSize": "13px", "color": GRAY, "marginLeft": "10px"},
            ),
        ], style={"display": "flex", "alignItems": "center", "marginRight": "36px"}),

        # Swatch 2 — navy blue = underemployment
        html.Div([
            html.Div(style={
                "width":        "28px",
                "height":       "16px",
                "background":   f"linear-gradient(to right, #ECF0F5, {NAVY})",
                "borderRadius": "3px",
                "flexShrink":   "0",
            }),
            html.Span(
                "Underemployment — real U-6 rate",
                style={"fontSize": "13px", "color": GRAY, "marginLeft": "10px"},
            ),
        ], style={"display": "flex", "alignItems": "center"}),

    ], style={
        "display":        "flex",
        "flexDirection":  "row",
        "alignItems":     "center",
        "justifyContent": "flex-start",
        "marginTop":      "16px",
        "paddingLeft":    "8px",
    }),

], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
