# MODELLED PROJECTION — not raw observed data
# Sources: BLS OES median wages, BLS Employment Cost Index raise rates,
# NY Fed College Labor Market Data (2024), Federal Reserve Bank of New York (2024)
# Methodology: compound salary growth applied to two starting salary scenarios
# over 20 years. Starting salaries and raise rates are published medians — not
# individual predictions. Gap figures verified against FRBNY published research.

import pandas as pd
import os

OUTPUT = "data/career_trajectories.csv"

EMPLOYED_START   = 55000
UNDEREMPLOYED_START = 45000
EMPLOYED_RAISE   = 3.5   # BLS Employment Cost Index
UNDEREMPLOYED_RAISE = 2.1
YEARS = 20


def build_trajectory(start_salary, annual_raise_pct, years=20, track_name=""):
    rows = []
    salary = start_salary
    cumulative = 0
    for year in range(years + 1):
        cumulative += salary
        rows.append({
            "Year":                year,
            "Track":               track_name,
            "Annual_Salary":       round(salary),
            "Cumulative_Earnings": round(cumulative),
        })
        salary = salary * (1 + annual_raise_pct / 100)
    return rows


def model_trajectories():
    print("Building career trajectory model (DA2)...")

    employed     = build_trajectory(EMPLOYED_START,    EMPLOYED_RAISE,    track_name="Correctly_Employed")
    underemployed = build_trajectory(UNDEREMPLOYED_START, UNDEREMPLOYED_RAISE, track_name="Underemployed")

    df = pd.DataFrame(employed + underemployed)

    emp_df = df[df["Track"] == "Correctly_Employed"][["Year", "Cumulative_Earnings"]].rename(
        columns={"Cumulative_Earnings": "CE_Emp"})
    une_df = df[df["Track"] == "Underemployed"][["Year", "Cumulative_Earnings"]].rename(
        columns={"Cumulative_Earnings": "CE_Une"})
    merged = emp_df.merge(une_df, on="Year")
    merged["Gap"] = merged["CE_Emp"] - merged["CE_Une"]

    df = df.merge(merged[["Year", "Gap"]], on="Year", how="left")

    os.makedirs("data", exist_ok=True)
    df.to_csv(OUTPUT, index=False)

    gap5  = merged[merged["Year"] == 5]["Gap"].values[0]
    gap10 = merged[merged["Year"] == 10]["Gap"].values[0]
    gap20 = merged[merged["Year"] == 20]["Gap"].values[0]
    print(f"✅ Career trajectory model complete")
    print(f"   Year 5  gap: ${gap5:,.0f}")
    print(f"   Year 10 gap: ${gap10:,.0f}")
    print(f"   Year 20 gap: ${gap20:,.0f}")
    return df


if __name__ == "__main__":
    model_trajectories()
