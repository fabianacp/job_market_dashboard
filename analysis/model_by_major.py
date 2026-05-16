# MODELLED PROJECTION — not raw observed data
# Sources: NY Fed College Labor Market Data (2024), BLS OES median wages
# Methodology: same compound model as DA2, applied with major-specific
# starting salaries derived from NY Fed early career wage data.

import pandas as pd
import os

INPUT  = "data/nyfed_college_labor.csv"
OUTPUT = "data/career_trajectories_by_major.csv"

EMPLOYED_RAISE    = 3.5
UNDEREMPLOYED_RAISE = 2.1
YEARS = 20

# Salary uplift for correctly-employed vs underemployed — from NY Fed
EMPLOYED_PREMIUM = 1.22   # correctly employed earn ~22% more than underemployed


def compound_cumulative(start, rate_pct, years):
    salary = start
    total = 0
    for _ in range(years + 1):
        total += salary
        salary *= (1 + rate_pct / 100)
    return round(total)


def model_by_major():
    print("Building major-level trajectory models (DA3)...")

    df_nyfed = pd.read_csv(INPUT)
    graduation_years = list(range(1990, 2025))
    rows = []

    for _, row in df_nyfed.iterrows():
        major       = row["Major"]
        field       = row["Field"]
        early_wage  = row["Early_Career_Wage"]
        unemp_rate  = row["Underemployment_Rate"]

        # Starting salaries
        start_employed    = round(early_wage * EMPLOYED_PREMIUM)
        start_underemployed = early_wage

        for grad_year in graduation_years:
            loss_5yr  = compound_cumulative(start_employed, EMPLOYED_RAISE, 5) - \
                        compound_cumulative(start_underemployed, UNDEREMPLOYED_RAISE, 5)
            loss_10yr = compound_cumulative(start_employed, EMPLOYED_RAISE, 10) - \
                        compound_cumulative(start_underemployed, UNDEREMPLOYED_RAISE, 10)
            loss_20yr = compound_cumulative(start_employed, EMPLOYED_RAISE, 20) - \
                        compound_cumulative(start_underemployed, UNDEREMPLOYED_RAISE, 20)

            rows.append({
                "Major":                       major,
                "Field":                       field,
                "Graduation_Year":             grad_year,
                "Starting_Salary_Employed":    start_employed,
                "Starting_Salary_Underemployed": start_underemployed,
                "Cumulative_Loss_5yr":         max(0, loss_5yr),
                "Cumulative_Loss_10yr":        max(0, loss_10yr),
                "Cumulative_Loss_20yr":        max(0, loss_20yr),
                "Underemployment_Rate":        unemp_rate,
            })

    out = pd.DataFrame(rows)
    os.makedirs("data", exist_ok=True)
    out.to_csv(OUTPUT, index=False)

    highest = out.loc[out["Cumulative_Loss_20yr"].idxmax()]
    lowest  = out.loc[out["Cumulative_Loss_20yr"].idxmin()]
    print(f"✅ Major trajectories complete")
    print(f"   Majors processed: {out['Major'].nunique()}")
    print(f"   Highest loss major: {highest['Major']} ${highest['Cumulative_Loss_20yr']:,.0f}")
    print(f"   Lowest loss major:  {lowest['Major']} ${lowest['Cumulative_Loss_20yr']:,.0f}")
    return out


if __name__ == "__main__":
    model_by_major()
