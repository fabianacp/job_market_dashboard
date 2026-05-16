import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import html, dcc
import dash_bootstrap_components as dbc

PLUM  = "#4C243B"
GRAY  = "#888888"
WHITE = "#FFFFFF"
FONT  = "Noto Sans, Inter, Arial, sans-serif"

INDUSTRY_COLORS = {
    "Technology":             "#4C243B",   # deep plum
    "Finance":                "#1A2A4C",   # deep navy
    "Healthcare":             "#7A4C5C",   # muted rose
    "Education":              "#1A6B4A",   # forest green
    "Manufacturing":          "#B7770D",   # amber
    "Government":             "#C9B8E8",   # soft lavender
    "Media & Communications": "#6B3FA0",   # medium violet
    "Leisure & Hospitality":  "#888888",   # neutral grey
}

try:
    df = pd.read_csv("data/bls_metro_job_openings.csv")
except FileNotFoundError:
    df = pd.DataFrame({
        "City": ["New York", "Los Angeles", "Chicago"],
        "State": ["NY", "CA", "IL"],
        "Lat": [40.71, 34.05, 41.88],
        "Lon": [-74.01, -118.24, -87.63],
        "Total_Openings": [100, 80, 60],
        "Per_Capita_Openings": [5.0, 6.0, 6.5],
        "Dominant_Industry": ["Technology", "Technology", "Finance"],
        "Tech_Pct": [50, 60, 20],
        "Finance_Pct": [20, 15, 40],
        "Health_Pct": [10, 10, 15],
        "Education_Pct": [5, 5, 5],
        "Manufacturing_Pct": [5, 5, 5],
        "Government_Pct": [5, 5, 5],
        "Media_Pct": [3, 3, 5],
        "Leisure_Pct": [2, 2, 5],
        "Population": [19000000, 13000000, 9000000],
    })


TOP_4_INDUSTRIES = {"Technology", "Finance", "Healthcare", "Government"}


def _bubble_size(val, all_vals):
    """Log-normalize val to a 12–80 px radius range (size_max=80)."""
    import math
    log_vals = [math.log10(v + 1) for v in all_vals]
    lo, hi   = min(log_vals), max(log_vals)
    if hi == lo:
        return 40
    return round(12 + (math.log10(val + 1) - lo) / (hi - lo) * 68)


def make_bubble_map(size_col="Total_Openings", show_text=False):
    # Filter to top 4 industries only
    visible = df[df["Dominant_Industry"].isin(TOP_4_INDUSTRIES)].copy()

    all_size_vals = visible[size_col].tolist()

    hover_template = (
        "<b>%{customdata[0]}, %{customdata[1]}</b><br><br>"
        "Total openings: %{customdata[2]:,}<br>"
        "Per capita: %{customdata[3]:,} per 100,000<br><br>"
        "<b>Top industries:</b><br>"
        "Tech: %{customdata[4]}%  Finance: %{customdata[7]}%<br>"
        "Healthcare: %{customdata[6]}%  Government: %{customdata[5]}%"
        "<extra></extra>"
    )

    fig = go.Figure()
    for _, row in visible.iterrows():
        size_val = row[size_col]
        color    = INDUSTRY_COLORS.get(row["Dominant_Industry"], "#888888")

        # Text label shown only in Per Capita mode
        label = f"{int(row['Per_Capita_Openings']):,}" if show_text else ""

        fig.add_trace(go.Scattergeo(
            lat=[row["Lat"]],
            lon=[row["Lon"]],
            mode="markers+text" if show_text else "markers",
            text=[label],
            textposition="top center",
            textfont=dict(size=9, color="#333333", family=FONT),
            marker=dict(
                size=_bubble_size(size_val, all_size_vals),
                color=color,
                opacity=0.85,
                line=dict(width=1, color="white"),
            ),
            customdata=[[
                row["City"], row["State"],
                int(row["Total_Openings"]),
                int(row["Per_Capita_Openings"]),
                round(row.get("Tech_Pct",       0), 1),
                round(row.get("Government_Pct", 0), 1),
                round(row.get("Health_Pct",     0), 1),
                round(row.get("Finance_Pct",    0), 1),
            ]],
            hovertemplate=hover_template,
            showlegend=False,
            name=row["Dominant_Industry"],
        ))

    fig.update_layout(
        geo=dict(
            scope="usa",
            # Show state outlines as subtle background
            showcoastlines=True,
            coastlinecolor="#DDDDDD",
            coastlinewidth=0.5,
            showland=True,
            landcolor="#F8F8F8",
            showframe=False,
            bgcolor=WHITE,
            showlakes=False,
            lakecolor=WHITE,
            showrivers=False,
            # Show state borders as very light lines
            showsubunits=True,
            subunitcolor="#E0E0E0",
            subunitwidth=0.5,
            # Show country border
            showcountries=False,
            projection_type="albers usa",
        ),
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        margin=dict(l=0, r=0, t=0, b=0),
        hoverlabel=dict(bgcolor="#1A1A1A", font_color=WHITE, font_size=12, bordercolor="#1A1A1A"),
        showlegend=False,
        dragmode=False,
    )
    return fig


def legend_items():
    items = []
    for industry, color in INDUSTRY_COLORS.items():
        if industry not in TOP_4_INDUSTRIES:
            continue
        items.append(html.Div([
            html.Span("●", style={"color": color, "fontSize": "18px", "marginRight": "8px"}),
            html.Span(industry, style={"fontSize": "20px", "color": "#333333"}),
        ], style={"marginBottom": "10px", "display": "flex", "alignItems": "center"}))
    return items


layout = html.Div([
    html.H2("Where Are the Jobs Actually Being Created?",
            style={"fontSize": "32px", "fontWeight": "bold", "color": "#333333", "margin": "0"}),
    html.P("Bubble size = job openings · Colour = dominant industry · Hover for city breakdown",
           style={"fontSize": "13px", "color": GRAY, "margin": "8px 0 24px 0"}),

    dbc.Row([
        dbc.Col(
            dcc.Graph(
                id="bubble-map",
                figure=make_bubble_map(),
                config={"displayModeBar": False},
                style={"height": "450px"},
            ),
            width=10,
        ),
        dbc.Col(
            html.Div(legend_items(), style={"paddingTop": "40px"}),
            width=2,
        ),
    ]),

    html.Div([
        dbc.ButtonGroup([
            dbc.Button("Total Openings", id="btn-total", n_clicks=0,
                       style={"backgroundColor": PLUM, "color": WHITE,
                              "border": f"1px solid {PLUM}", "fontSize": "13px"}),
            dbc.Button("Per Capita", id="btn-percap", n_clicks=0,
                       style={"backgroundColor": WHITE, "color": PLUM,
                              "border": f"1px solid {PLUM}", "fontSize": "13px"}),
        ], size="sm"),
    ], style={"textAlign": "left", "marginTop": "16px"}),
], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
