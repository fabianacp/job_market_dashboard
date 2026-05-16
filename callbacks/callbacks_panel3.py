import pandas as pd
from dash import Input, Output, State
from dash.exceptions import PreventUpdate

PLUM  = "#4C243B"
GRAY  = "#888888"
WHITE = "#FFFFFF"

# Nominal salary growth rate per year (BLS Employment Cost Index ~3.5%)
# Salaries are higher in 2024 than 2000, so a 2024 graduate's
# earnings gap is proportionally larger in nominal dollar terms.
ANNUAL_SALARY_GROWTH = 0.035
BASE_YEAR = 1990

try:
    df_major = pd.read_csv("data/career_trajectories_by_major.csv")
except FileNotFoundError:
    df_major = pd.DataFrame()


def register(app):

    @app.callback(
        Output("typewriter-target",   "data"),
        Output("typewriter-interval", "disabled"),
        Output("typewriter-interval", "n_intervals"),
        Output("typewriter-interval", "max_intervals"),
        Input("major-dropdown",       "value"),
        Input("year-slider",          "value"),
    )
    def on_input_change(major, year):
        if not major or not year or df_major.empty:
            return "", True, 0, 0

        row = df_major[(df_major["Major"] == major) & (df_major["Graduation_Year"] == year)]
        if row.empty:
            return "", True, 0, 0

        base_loss = row.iloc[0]["Cumulative_Loss_20yr"]

        # Nominal salary inflation since 2000: a 2024 graduate earns more in
        # dollar terms, so the earnings gap is proportionally larger.
        # 2000 → 1.0×, 2012 → ~1.52×, 2024 → ~2.31×
        inflation_factor = (1 + ANNUAL_SALARY_GROWTH) ** (year - BASE_YEAR)
        adjusted_loss = int(base_loss * inflation_factor)

        target_str = f"${adjusted_loss:,}"
        return target_str, False, 0, len(target_str)

    @app.callback(
        Output("result-display",      "children"),
        Input("typewriter-interval",  "n_intervals"),
        State("typewriter-target",    "data"),
        State("typewriter-interval",  "disabled"),
    )
    def typewriter_tick(n, target, disabled):
        if disabled or not target or n is None:
            raise PreventUpdate
        revealed = target[:n]
        return revealed if revealed else "—"
