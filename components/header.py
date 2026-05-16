from dash import html
import dash_bootstrap_components as dbc

PLUM  = "#4C243B"
GRAY  = "#888888"
WHITE = "#FFFFFF"
FONT  = "Noto Sans, Inter, Arial, sans-serif"

layout = html.Div([
    html.H1(
        "The Unlevel Playing Field",
        style={
            "fontSize":    "72px",
            "fontWeight":  "bold",
            "color":       PLUM,
            "textAlign":   "center",
            "margin":      "0",
            "lineHeight":  "1.1",
        }
    ),
    html.P(
        "How your first job determines the rest of your career — a data investigation",
        style={
            "fontSize":   "20px",
            "color":      GRAY,
            "textAlign":  "center",
            "margin":     "16px 0 0 0",
        }
    ),
    html.P(
        "Data: BLS · USAJobs · Census Bureau · NY Fed · Burning Glass Institute",
        style={
            "fontSize":   "11px",
            "color":      "#AAAAAA",
            "textAlign":  "center",
            "margin":     "12px 0 0 0",
        }
    ),
], style={
    "backgroundColor": WHITE,
    "fontFamily":      FONT,
    "paddingTop":      "80px",
    "paddingBottom":   "60px",
    "paddingLeft":     "80px",
    "paddingRight":    "80px",
})
