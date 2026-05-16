from dash import Input, Output, clientside_callback


def register(app):
    # Panel 2's chart is built statically with the trajectory data.
    # Scroll-triggered animation is handled via clientside JS
    # because Dash server callbacks cannot respond to scroll position.
    # The chart already contains all data; the animation frame
    # is handled by Plotly's built-in transition on initial render.
    pass
