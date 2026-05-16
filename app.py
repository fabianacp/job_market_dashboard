import dash
import dash_bootstrap_components as dbc
from dash import html

from components import header, panel1_map, panel2_trap, panel3_calculator
from components import panel4_geography, panel5_network, panel6_works, panel7_doors

FONT_FAMILY = "Noto Sans, Inter, Arial, sans-serif"

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
)

app.title = "The Unlevel Playing Field"

app.layout = html.Div([
    header.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel1_map.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel2_trap.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel3_calculator.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel4_geography.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel5_network.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel6_works.layout,
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    panel7_doors.layout,
   html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    html.Iframe(
        src="/assets/frontend/index.html",
        style={"width": "100%", "height": "1150px", "border": "none", "overflow": "hidden"}
    ),
    html.Hr(style={"borderColor": "#F0F0F0", "margin": "0"}),
    html.Iframe(
        src="/assets/counter_panel.html",
        style={"width": "100%", "height": "1170px", "border": "none"}
    ),

], style={
    "backgroundColor": "#FFFFFF",
    "fontFamily":      FONT_FAMILY,
    "margin":          "0",
    "padding":         "0",
})

# Register all callbacks
from callbacks import callbacks_panel1, callbacks_panel2, callbacks_panel3, callbacks_panel4
callbacks_panel1.register(app)
callbacks_panel2.register(app)
callbacks_panel3.register(app)
callbacks_panel4.register(app)

if __name__ == "__main__":
    app.run(debug=True)
