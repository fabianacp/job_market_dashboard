import pandas as pd
from dash import Input, Output, State, html

PLUM  = "#4C243B"
NAVY  = "#1A2A4C"
GRAY  = "#888888"
WHITE = "#FFFFFF"

# State A: U-3 official unemployment
STATE_A = {
    "counter_target": 4_900_000,
    "subtitle":       "Americans currently unemployed",
    "rate_col":       "Unemployment_Rate",
    "colors":         ["#F5ECF0", "#4C243B"],
    "grad_top":       PLUM,
    "grad_bot":       "#F5ECF0",
    "counter_color":  PLUM,
}

# State B: U-6 real underemployment
STATE_B = {
    "counter_target": 8_200_000,
    "subtitle":       "Americans underemployed — the real number",
    "rate_col":       "Underemployment_Rate",
    "colors":         ["#ECF0F5", "#1A2A4C"],
    "grad_top":       NAVY,
    "grad_bot":       "#ECF0F5",
    "counter_color":  NAVY,
}


def register(app):
    from components.panel1_map import make_choropleth, gradient_div

    # Toggle map state every 4 seconds
    @app.callback(
        Output("map-state", "data"),
        Input("map-cycle-interval", "n_intervals"),
        State("map-state", "data"),
    )
    def cycle_map_state(n, current_state):
        return 1 - (current_state or 0)

    # Update counter display (count-up on initial load)
    @app.callback(
        Output("counter-display", "children"),
        Output("counter-display", "style"),
        Input("counter-interval",  "n_intervals"),
        Input("map-state",         "data"),
    )
    def update_counter(n_count, state):
        state = state or 0
        cfg   = STATE_A if state == 0 else STATE_B
        target = cfg["counter_target"]

        # Ease-in-out count-up
        t      = min((n_count or 0) / 120, 1.0)
        eased  = t * t * (3 - 2 * t)
        value  = int(eased * target)
        # Once count-up completes, snap to target on future cycles
        if (n_count or 0) >= 120:
            value = target

        style = {
            "fontSize": "72px", "fontWeight": "bold",
            "color": cfg["counter_color"],
            "textAlign": "center", "margin": "0",
            "transition": "color 0.8s ease",
        }
        return f"{value:,}", style

    # Update subtitle, map and legend together on state change
    @app.callback(
        Output("counter-subtitle", "children"),
        Output("choropleth-map",   "figure"),
        Output("gradient-legend",  "children"),
        Input("map-state", "data"),
    )
    def update_map(state):
        state = state or 0
        cfg   = STATE_A if state == 0 else STATE_B
        fig   = make_choropleth(cfg["rate_col"], cfg["colors"])
        legend = gradient_div(cfg["grad_top"], cfg["grad_bot"])

        bold_word = html.Span(
            "unemployed" if state == 0 else "underemployed",
            style={"fontSize": "25px", "fontWeight": "bold"},
        )

        if state == 0:
            subtitle_children = ["Americans currently ", bold_word]
        else:
            subtitle_children = ["Americans ", bold_word, " — the real number"]

        return subtitle_children, fig, legend
