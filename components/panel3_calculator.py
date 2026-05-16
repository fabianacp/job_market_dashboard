import pandas as pd
from dash import html, dcc
import dash_bootstrap_components as dbc

PLUM  = "#4C243B"
NAVY  = "#1A2A4C"
GRAY  = "#888888"
WHITE = "#FFFFFF"
FONT  = "Noto Sans, Inter, Arial, sans-serif"

try:
    df_major = pd.read_csv("data/career_trajectories_by_major.csv")
except FileNotFoundError:
    df_major = pd.DataFrame()

MAJOR_OPTIONS = [
    {"label": "── STEM ──",                    "value": "",             "disabled": True},
    {"label": "Computer Science",               "value": "Computer Science"},
    {"label": "Data Science / Statistics",      "value": "Data Science / Statistics"},
    {"label": "Engineering (General)",          "value": "Engineering (General)"},
    {"label": "Biology / Life Sciences",        "value": "Biology / Life Sciences"},
    {"label": "Chemistry",                      "value": "Chemistry"},
    {"label": "Mathematics",                    "value": "Mathematics"},
    {"label": "Physics",                        "value": "Physics"},
    {"label": "Environmental Science",          "value": "Environmental Science"},
    {"label": "Nursing / Health Sciences",      "value": "Nursing / Health Sciences"},
    {"label": "── Business ──",                 "value": "",             "disabled": True},
    {"label": "Business Administration",        "value": "Business Administration"},
    {"label": "Finance",                        "value": "Finance"},
    {"label": "Accounting",                     "value": "Accounting"},
    {"label": "Economics",                      "value": "Economics"},
    {"label": "Marketing",                      "value": "Marketing"},
    {"label": "Management",                     "value": "Management"},
    {"label": "Supply Chain / Logistics",       "value": "Supply Chain / Logistics"},
    {"label": "Entrepreneurship",               "value": "Entrepreneurship"},
    {"label": "── Social Sciences ──",          "value": "",             "disabled": True},
    {"label": "Psychology",                     "value": "Psychology"},
    {"label": "Sociology",                      "value": "Sociology"},
    {"label": "Political Science",              "value": "Political Science"},
    {"label": "International Relations",        "value": "International Relations"},
    {"label": "Anthropology",                   "value": "Anthropology"},
    {"label": "Criminal Justice",               "value": "Criminal Justice"},
    {"label": "Social Work",                    "value": "Social Work"},
    {"label": "── Arts & Humanities ──",        "value": "",             "disabled": True},
    {"label": "Journalism / Communications",    "value": "Journalism / Communications"},
    {"label": "English / Literature",           "value": "English / Literature"},
    {"label": "History",                        "value": "History"},
    {"label": "Philosophy",                     "value": "Philosophy"},
    {"label": "Fine Arts",                      "value": "Fine Arts"},
    {"label": "Graphic Design",                 "value": "Graphic Design"},
    {"label": "Film / Media Studies",           "value": "Film / Media Studies"},
    {"label": "Music",                          "value": "Music"},
    {"label": "Architecture",                   "value": "Architecture"},
    {"label": "── Education ──",                "value": "",             "disabled": True},
    {"label": "Elementary Education",           "value": "Elementary Education"},
    {"label": "Secondary Education",            "value": "Secondary Education"},
    {"label": "Special Education",              "value": "Special Education"},
    {"label": "Early Childhood Education",      "value": "Early Childhood Education"},
    {"label": "── Health & Medicine ──",        "value": "",             "disabled": True},
    {"label": "Pre-Medicine",                   "value": "Pre-Medicine"},
    {"label": "Public Health",                  "value": "Public Health"},
    {"label": "Kinesiology / Exercise Science", "value": "Kinesiology / Exercise Science"},
    {"label": "Nutrition / Dietetics",          "value": "Nutrition / Dietetics"},
    {"label": "Pharmacy",                       "value": "Pharmacy"},
]


layout = html.Div([
    html.H2("What Did Your First Job Cost You?",
            style={"fontSize": "32px", "fontWeight": "bold", "color": PLUM, "margin": "0"}),
    html.P("Enter your major and graduation year to see your estimated lifetime earnings impact",
           style={"fontSize": "13px", "color": GRAY, "margin": "8px 0 32px 0"}),

    dbc.Row([
        dbc.Col([
            dcc.Dropdown(
                id="major-dropdown",
                options=[o for o in MAJOR_OPTIONS if not o.get("disabled")],
                placeholder="Select your major",
                style={"fontFamily": FONT},
                clearable=False,
            ),
        ], width=6),
        dbc.Col([
            # Slider: 2000 on left → 2024 on right, year tooltip always visible
            dcc.Slider(
                id="year-slider",
                min=1990,
                max=2024,
                step=1,
                value=2010,
                marks={1990: {"label": "1990"}, 2000: {"label": "2000"},
                       2012: {"label": "2012"}, 2024: {"label": "2024"}},
                tooltip={"placement": "top", "always_visible": True},
                updatemode="drag",
            ),
        ], width=6),
    ], style={"marginBottom": "32px"}),

    # Typewriter interval and store
    dcc.Interval(id="typewriter-interval", interval=150, n_intervals=0, disabled=True, max_intervals=0),
    dcc.Store(id="typewriter-target", data=""),

    # Result box — full width, no mini chart
    dbc.Row([
        dbc.Col([
            html.Div([
                html.P("estimated lifetime earnings lost",
                       style={"fontSize": "13px", "color": GRAY, "margin": "0 0 8px 0",
                              "textAlign": "center"}),
                html.H2(id="result-display", children="—",
                        style={"fontSize": "72px", "fontWeight": "bold", "color": PLUM,
                               "margin": "0", "textAlign": "center"}),
                html.P("compared to a peer who started in a college-level role",
                       style={"fontSize": "13px", "color": GRAY, "margin": "8px 0 0 0",
                              "textAlign": "center"}),
            ], style={
                "backgroundColor": WHITE,
                "border":          "1px solid #F5ECF0",
                "padding":         "48px 24px",
                "borderRadius":    "4px",
            }),
        ], width=8, className="mx-auto"),
    ]),

    html.P(
        "Estimates based on NY Fed College Labor Market Data and BLS Occupational Employment "
        "Statistics median wages. Individual outcomes vary. This calculator models the statistical "
        "average for each major — not a guarantee.",
        className="methodology-note",
    ),
], className="panel-container", style={"backgroundColor": WHITE, "fontFamily": FONT})
