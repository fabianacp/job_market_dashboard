from dash import Input, Output, State

PLUM  = "#4C243B"
WHITE = "#FFFFFF"


def register(app):
    from components.panel4_geography import make_bubble_map

    @app.callback(
        Output("bubble-map",  "figure"),
        Output("btn-total",   "style"),
        Output("btn-percap",  "style"),
        Input("btn-total",    "n_clicks"),
        Input("btn-percap",   "n_clicks"),
    )
    def toggle_bubble_map(n_total, n_percap):
        n_total  = n_total  or 0
        n_percap = n_percap or 0

        use_total = n_percap <= n_total
        size_col  = "Total_Openings" if use_total else "Per_Capita_Openings"
        fig       = make_bubble_map(size_col, show_text=not use_total)

        style_active   = {"backgroundColor": PLUM, "color": WHITE,
                          "border": f"1px solid {PLUM}", "fontSize": "13px"}
        style_inactive = {"backgroundColor": WHITE, "color": PLUM,
                          "border": f"1px solid {PLUM}", "fontSize": "13px"}

        return (
            fig,
            style_active   if use_total else style_inactive,
            style_inactive if use_total else style_active,
        )
