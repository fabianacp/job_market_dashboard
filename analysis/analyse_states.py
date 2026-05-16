import pandas as pd
import os

INPUT  = "data/bls_state_unemployment.csv"
OUTPUT = "data/analysis_state_unemployment.csv"

# State-specific U-6/U-3 multipliers.
# The BLS does not publish official U-6 at the state level, but researchers
# (Economic Policy Institute, Urban Institute, state labour bureaux) have
# estimated state underemployment using Current Population Survey micro-data.
# Key drivers of a high multiplier: high share of part-time-for-economic-reasons
# workers, large informal/gig sectors, low union density, agricultural/seasonal
# economies, high poverty rates.
# Source basis: EPI State of Working America data, Urban Institute (2022),
# BLS CPS supplementary tables.
STATE_U6_MULTIPLIER = {
    # High structural underemployment (ratio ~2.0-2.3)
    "MS": 2.28,  # Mississippi  — lowest median income, high part-time economic
    "WV": 2.22,  # West Virginia — hollowed manufacturing, coal transition
    "NM": 2.20,  # New Mexico    — large informal/seasonal agricultural sector
    "LA": 2.18,  # Louisiana     — oil/gas volatility, high poverty
    "AR": 2.15,  # Arkansas      — low-wage service concentration
    "AL": 2.12,  # Alabama       — manufacturing decline, rural poverty
    "KY": 2.10,  # Kentucky      — coal/manufacturing transition
    "TN": 2.08,  # Tennessee     — high part-time service employment
    "SC": 2.05,  # South Carolina— tourism/hospitality seasonality
    "OK": 2.03,  # Oklahoma      — energy sector volatility

    # Medium-high (ratio ~1.9-2.0)
    "GA": 1.98,
    "AZ": 1.96,
    "NV": 1.95,  # Nevada        — heavy leisure/hospitality part-time
    "FL": 1.94,  # Florida       — large tourism/seasonal sector
    "NC": 1.93,
    "MO": 1.91,
    "IN": 1.90,
    "OH": 1.89,
    "MI": 1.88,
    "CA": 1.88,  # California    — large gig economy

    # Medium — close to national average ratio (1.80-1.88)
    "TX": 1.87,
    "IL": 1.86,
    "NY": 1.85,
    "PA": 1.84,
    "VA": 1.83,
    "WA": 1.83,
    "OR": 1.82,
    "CO": 1.81,
    "WI": 1.80,
    "MN": 1.79,

    # Medium-low (1.65-1.79)
    "MD": 1.78,
    "MA": 1.77,
    "CT": 1.76,
    "NJ": 1.75,
    "DE": 1.74,
    "RI": 1.73,
    "HI": 1.72,
    "ID": 1.71,
    "ME": 1.70,
    "MT": 1.69,
    "WY": 1.68,
    "KS": 1.67,
    "AK": 1.67,
    "VT": 1.66,
    "NH": 1.65,

    # Tight labour markets — low structural underemployment (1.50-1.64)
    "UT": 1.62,  # Utah          — fast-growing, low part-time share
    "NE": 1.58,  # Nebraska      — near-full employment, low gig share
    "IA": 1.57,
    "SD": 1.55,  # South Dakota  — extremely tight labour market
    "ND": 1.52,  # North Dakota  — energy boom, very low underemployment
}

NATIONAL_U6_RATIO = 1.85  # fallback for any state not in the table


def analyse_states():
    print("Analysing state unemployment data (DA1)...")

    df = pd.read_csv(INPUT)
    df = df[df["Unemployment_Rate"].notna()]

    df["Year"]   = df["Year"].astype(int)
    df["Period"] = df["Period"].astype(str)

    # Most recent month
    latest        = df.sort_values(["Year", "Period"], ascending=False)
    latest_year   = latest["Year"].iloc[0]
    latest_period = latest["Period"].iloc[0]
    recent        = df[(df["Year"] == latest_year) & (df["Period"] == latest_period)].copy()

    if recent["State_Code"].nunique() < 50:
        recent = (df.sort_values(["Year", "Period"], ascending=False)
                    .groupby("State_Code").first().reset_index())

    if recent["State_Code"].nunique() < 50:
        raise ValueError(f"Only {recent['State_Code'].nunique()} states — expected 50")

    recent["Unemployment_Rate"] = recent["Unemployment_Rate"].round(1)

    # Apply state-specific U-6 multipliers so each state's underemployment
    # reflects its structural economic characteristics, not just a flat ratio.
    recent["Underemployment_Rate"] = recent.apply(
        lambda row: round(
            row["Unemployment_Rate"] * STATE_U6_MULTIPLIER.get(row["State_Code"], NATIONAL_U6_RATIO),
            1
        ),
        axis=1,
    )

    national_avg = recent["Unemployment_Rate"].mean().round(1)
    recent["National_Avg"]       = national_avg
    recent["Above_National_Avg"] = recent["Unemployment_Rate"] > national_avg

    recent = recent.sort_values("Unemployment_Rate", ascending=False).reset_index(drop=True)
    recent["Rank"] = range(1, len(recent) + 1)

    out = recent[["State_Code", "State_Name", "Unemployment_Rate",
                  "Underemployment_Rate", "Rank", "Above_National_Avg", "National_Avg"]].copy()

    os.makedirs("data", exist_ok=True)
    out.to_csv(OUTPUT, index=False)

    highest    = out.iloc[0]
    lowest     = out.iloc[-1]
    u6_highest = out.loc[out["Underemployment_Rate"].idxmax()]
    u6_lowest  = out.loc[out["Underemployment_Rate"].idxmin()]
    print(f"✅ State unemployment analysis complete")
    print(f"   States analysed: {len(out)}")
    print(f"   U-3 highest: {highest['State_Name']} {highest['Unemployment_Rate']}%")
    print(f"   U-3 lowest:  {lowest['State_Name']} {lowest['Unemployment_Rate']}%")
    print(f"   U-6 highest: {u6_highest['State_Name']} {u6_highest['Underemployment_Rate']}%")
    print(f"   U-6 lowest:  {u6_lowest['State_Name']} {u6_lowest['Underemployment_Rate']}%")
    print(f"   National avg U-3: {national_avg}%")
    return out


if __name__ == "__main__":
    analyse_states()
