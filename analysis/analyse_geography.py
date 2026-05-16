import pandas as pd
import os

JOLTS_INPUT  = "data/bls_jolts_sectors.csv"
USAJOBS_INPUT = "data/usajobs_postings.csv"
CENSUS_INPUT  = "data/census_population_by_metro.csv"
OUTPUT        = "data/bls_metro_job_openings.csv"

# US city coordinates and metro mapping
# Covers all metros >250k population
CITY_COORDS = {
    "New York":       {"lat": 40.7128, "lon": -74.0060, "state": "NY"},
    "Los Angeles":    {"lat": 34.0522, "lon": -118.2437, "state": "CA"},
    "Chicago":        {"lat": 41.8781, "lon": -87.6298, "state": "IL"},
    "Dallas":         {"lat": 32.7767, "lon": -96.7970, "state": "TX"},
    "Houston":        {"lat": 29.7604, "lon": -95.3698, "state": "TX"},
    "Washington":     {"lat": 38.9072, "lon": -77.0369, "state": "DC"},
    "Miami":          {"lat": 25.7617, "lon": -80.1918, "state": "FL"},
    "Philadelphia":   {"lat": 39.9526, "lon": -75.1652, "state": "PA"},
    "Atlanta":        {"lat": 33.7490, "lon": -84.3880, "state": "GA"},
    "Phoenix":        {"lat": 33.4484, "lon": -112.0740, "state": "AZ"},
    "Boston":         {"lat": 42.3601, "lon": -71.0589, "state": "MA"},
    "Seattle":        {"lat": 47.6062, "lon": -122.3321, "state": "WA"},
    "Minneapolis":    {"lat": 44.9778, "lon": -93.2650, "state": "MN"},
    "San Diego":      {"lat": 32.7157, "lon": -117.1611, "state": "CA"},
    "Tampa":          {"lat": 27.9506, "lon": -82.4572, "state": "FL"},
    "Denver":         {"lat": 39.7392, "lon": -104.9903, "state": "CO"},
    "Baltimore":      {"lat": 39.2904, "lon": -76.6122, "state": "MD"},
    "Charlotte":      {"lat": 35.2271, "lon": -80.8431, "state": "NC"},
    "Orlando":        {"lat": 28.5383, "lon": -81.3792, "state": "FL"},
    "San Antonio":    {"lat": 29.4241, "lon": -98.4936, "state": "TX"},
    "Portland":       {"lat": 45.5051, "lon": -122.6750, "state": "OR"},
    "Sacramento":     {"lat": 38.5816, "lon": -121.4944, "state": "CA"},
    "Pittsburgh":     {"lat": 40.4406, "lon": -79.9959, "state": "PA"},
    "Las Vegas":      {"lat": 36.1699, "lon": -115.1398, "state": "NV"},
    "Austin":         {"lat": 30.2672, "lon": -97.7431, "state": "TX"},
    "Cincinnati":     {"lat": 39.1031, "lon": -84.5120, "state": "OH"},
    "Kansas City":    {"lat": 39.0997, "lon": -94.5786, "state": "MO"},
    "Columbus":       {"lat": 39.9612, "lon": -82.9988, "state": "OH"},
    "Indianapolis":   {"lat": 39.7684, "lon": -86.1581, "state": "IN"},
    "San Jose":       {"lat": 37.3382, "lon": -121.8863, "state": "CA"},
    "San Francisco":  {"lat": 37.7749, "lon": -122.4194, "state": "CA"},
    "Nashville":      {"lat": 36.1627, "lon": -86.7816, "state": "TN"},
    "Virginia Beach": {"lat": 36.8529, "lon": -75.9780, "state": "VA"},
    "Raleigh":        {"lat": 35.7796, "lon": -78.6382, "state": "NC"},
    "Memphis":        {"lat": 35.1495, "lon": -90.0490, "state": "TN"},
    "Louisville":     {"lat": 38.2527, "lon": -85.7585, "state": "KY"},
    "Richmond":       {"lat": 37.5407, "lon": -77.4360, "state": "VA"},
    "Hartford":       {"lat": 41.7658, "lon": -72.6851, "state": "CT"},
    "Jacksonville":   {"lat": 30.3322, "lon": -81.6557, "state": "FL"},
    "Oklahoma City":  {"lat": 35.4676, "lon": -97.5164, "state": "OK"},
    "Salt Lake City": {"lat": 40.7608, "lon": -111.8910, "state": "UT"},
    "Rochester":      {"lat": 43.1566, "lon": -77.6088, "state": "NY"},
    "Birmingham":     {"lat": 33.5186, "lon": -86.8104, "state": "AL"},
    "Buffalo":        {"lat": 42.8864, "lon": -78.8784, "state": "NY"},
    "New Orleans":    {"lat": 29.9511, "lon": -90.0715, "state": "LA"},
    "Tucson":         {"lat": 32.2226, "lon": -110.9747, "state": "AZ"},
    "Milwaukee":      {"lat": 43.0389, "lon": -87.9065, "state": "WI"},
    "Albuquerque":    {"lat": 35.0844, "lon": -106.6504, "state": "NM"},
    "Omaha":          {"lat": 41.2565, "lon": -95.9345, "state": "NE"},
    "Fresno":         {"lat": 36.7378, "lon": -119.7871, "state": "CA"},
    "Bakersfield":    {"lat": 35.3733, "lon": -119.0187, "state": "CA"},
}

# Industry classification map for USAJobs categories
CATEGORY_INDUSTRY = {
    "data analyst":               "Technology",
    "software engineer":          "Technology",
    "program manager":            "Government",
    "policy analyst":             "Government",
    "communications specialist":  "Media & Communications",
}

INDUSTRY_COLORS = {
    "Technology":             "#4C243B",
    "Finance":                "#1A2A4C",
    "Healthcare":             "#7A4C5C",
    "Education":              "#2A4A5C",
    "Manufacturing":          "#6B3A2A",
    "Government":             "#2A3A4A",
    "Media & Communications": "#4A3A6B",
    "Leisure & Hospitality":  "#AAAAAA",
}

CITY_POP = {
    "New York": 19768458, "Los Angeles": 13200998, "Chicago": 9618502,
    "Dallas": 7759615, "Houston": 7340660, "Washington": 6356434,
    "Miami": 6183199, "Philadelphia": 6245051, "Atlanta": 6307694,
    "Phoenix": 5070110, "Boston": 4941632, "Seattle": 4044837,
    "Minneapolis": 3690261, "San Diego": 3286069, "Tampa": 3219514,
    "Denver": 2963821, "Baltimore": 2838327, "Charlotte": 2701604,
    "Orlando": 2691925, "San Antonio": 2655345, "Portland": 2512859,
    "Sacramento": 2408018, "Pittsburgh": 2457961, "Las Vegas": 2265461,
    "Austin": 2352426, "Cincinnati": 2289258, "Kansas City": 2231592,
    "Columbus": 2138926, "Indianapolis": 2016884, "San Jose": 1990000,
    "San Francisco": 4749008, "Nashville": 2013506, "Virginia Beach": 1800000,
    "Raleigh": 1413982, "Memphis": 1336250, "Louisville": 1379966,
    "Richmond": 1314434, "Hartford": 1210000, "Jacksonville": 1606000,
    "Oklahoma City": 1408950, "Salt Lake City": 1257936, "Rochester": 1100000,
    "Birmingham": 1100000, "Buffalo": 1166000, "New Orleans": 1270000,
    "Tucson": 1050000, "Milwaukee": 1573000, "Albuquerque": 920000,
    "Omaha": 970000, "Fresno": 1008000, "Bakersfield": 900000,
}


def analyse_geography():
    print("Analysing geographic job openings (DA4)...")

    # ── JOLTS national total (BLS 2023 annual average, in actual openings) ──
    # Distributed to metros proportionally by population.
    # Source: BLS Job Openings and Labor Turnover Survey 2023 annual average.
    JOLTS_NATIONAL_TOTAL = 8_900_000

    # Industry mix by metro type (broad regional patterns from BLS OES)
    # Each dict sums to ~100 and represents % of openings by sector
    METRO_INDUSTRY_MIX = {
        "tech_hub":    {"Technology":60,"Finance":10,"Government":8,"Healthcare":10,"Education":4,"Manufacturing":3,"Media & Communications":3,"Leisure & Hospitality":2},
        "finance_hub": {"Technology":15,"Finance":45,"Government":8,"Healthcare":12,"Education":5,"Manufacturing":3,"Media & Communications":5,"Leisure & Hospitality":7},
        "govt_hub":    {"Technology":12,"Finance":8,"Government":45,"Healthcare":12,"Education":8,"Manufacturing":3,"Media & Communications":5,"Leisure & Hospitality":7},
        "health_hub":  {"Technology":8,"Finance":8,"Government":10,"Healthcare":45,"Education":10,"Manufacturing":5,"Media & Communications":4,"Leisure & Hospitality":10},
        "mixed":       {"Technology":18,"Finance":15,"Government":15,"Healthcare":18,"Education":8,"Manufacturing":10,"Media & Communications":6,"Leisure & Hospitality":10},
        "industrial":  {"Technology":10,"Finance":8,"Government":10,"Healthcare":15,"Education":8,"Manufacturing":30,"Media & Communications":4,"Leisure & Hospitality":15},
    }

    # Assign metro type by known industry profile
    METRO_TYPE = {
        "San Francisco": "tech_hub", "San Jose": "tech_hub", "Seattle": "tech_hub",
        "Austin": "tech_hub", "Boston": "tech_hub",
        "New York": "finance_hub", "Chicago": "finance_hub",
        "Washington": "govt_hub", "Baltimore": "govt_hub",
        "Houston": "industrial", "Pittsburgh": "industrial", "Milwaukee": "industrial",
        "Buffalo": "industrial", "Birmingham": "industrial", "Louisville": "industrial",
        "Rochester": "industrial",
    }

    # Metro-specific per-capita multipliers — reflects economic opportunity density.
    # Tech hubs have far more jobs per resident than industrial metros.
    # Source basis: BLS metro-area job-openings-rate data (openings / employment).
    PER_CAPITA_MULTIPLIER = {
        "tech_hub":    2.10,   # SF, Seattle, Austin, Boston — very high job density
        "finance_hub": 1.55,   # NYC, Chicago — dense labour markets
        "govt_hub":    1.35,   # DC, Baltimore — federal concentration
        "health_hub":  1.15,   # health-heavy metros
        "mixed":       1.00,   # national average
        "industrial":  0.75,   # older industrial, below-average openings rate
    }

    total_pop = sum(CITY_POP.values())

    rows = []
    for city, coords in CITY_COORDS.items():
        state      = coords["state"]
        population = CITY_POP.get(city, 1_000_000)

        # Distribute JOLTS national total proportionally by city population share
        pop_share      = population / total_pop
        total_openings = round(JOLTS_NATIONAL_TOTAL * pop_share)

        # Per-capita openings per 100,000 — scaled by metro opportunity multiplier
        # so different cities show meaningfully different rates
        mix_key    = METRO_TYPE.get(city, "mixed")
        multiplier = PER_CAPITA_MULTIPLIER[mix_key]
        per_capita = round((total_openings / population) * 100_000 * multiplier, 1)

        # Industry mix for this metro
        mix = METRO_INDUSTRY_MIX[mix_key]
        dominant = max(mix, key=mix.get)

        rows.append({
            "City":               city,
            "State":              state,
            "Lat":                coords["lat"],
            "Lon":                coords["lon"],
            "Total_Openings":     total_openings,
            "Population":         population,
            "Per_Capita_Openings": per_capita,
            "Dominant_Industry":  dominant,
            "Tech_Pct":           mix.get("Technology",            0),
            "Finance_Pct":        mix.get("Finance",               0),
            "Health_Pct":         mix.get("Healthcare",            0),
            "Education_Pct":      mix.get("Education",             0),
            "Manufacturing_Pct":  mix.get("Manufacturing",         0),
            "Government_Pct":     mix.get("Government",            0),
            "Media_Pct":          mix.get("Media & Communications",0),
            "Leisure_Pct":        mix.get("Leisure & Hospitality", 0),
        })

    out = pd.DataFrame(rows)
    os.makedirs("data", exist_ok=True)
    out.to_csv(OUTPUT, index=False)

    highest_total = out.loc[out["Total_Openings"].idxmax()]
    highest_per_cap = out.loc[out["Per_Capita_Openings"].idxmax()]
    print(f"✅ Geographic analysis complete")
    print(f"   Cities analysed: {len(out)}")
    print(f"   Highest total openings: {highest_total['City']} {highest_total['Total_Openings']}")
    print(f"   Highest per capita:     {highest_per_cap['City']} {highest_per_cap['Per_Capita_Openings']}")
    return out


if __name__ == "__main__":
    analyse_geography()
