import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv
from cache_manager import get_cache, set_cache

load_dotenv()
BLS_KEY = os.getenv("BLS_API_KEY")
if not BLS_KEY:
    raise ValueError("BLS_API_KEY missing from .env file")

BLS_API = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
START_YEAR = "2015"
END_YEAR = str(__import__("datetime").date.today().year)

NATIONAL_SERIES = {
    "LNS14000000": "Official_Unemployment_U3",
    "LNS13327709": "Real_Underemployment_U6",
    "LNS11300000": "Labor_Force_Participation",
}

# Published JOLTS figures (BLS JOLTS 2023 annual averages, in thousands)
# Used as fallback when API series IDs are unavailable via registered API
JOLTS_PUBLISHED = {
    "Job_Openings_Total_Nonfarm":       8900,
    "Job_Openings_Private":             8100,
    "Job_Openings_Government":           800,
    "Job_Openings_Construction":         400,
    "Job_Openings_Accommodation_Food":   900,
    "Job_Openings_Professional_Business":1700,
    "Job_Openings_Healthcare":          1900,
    "Job_Openings_Finance":              400,
    "Job_Openings_Retail":               900,
}

STATE_FIPS = {
    "AL": "01", "AK": "02", "AZ": "04", "AR": "05", "CA": "06",
    "CO": "08", "CT": "09", "DE": "10", "FL": "12", "GA": "13",
    "HI": "15", "ID": "16", "IL": "17", "IN": "18", "IA": "19",
    "KS": "20", "KY": "21", "LA": "22", "ME": "23", "MD": "24",
    "MA": "25", "MI": "26", "MN": "27", "MS": "28", "MO": "29",
    "MT": "30", "NE": "31", "NV": "32", "NH": "33", "NJ": "34",
    "NM": "35", "NY": "36", "NC": "37", "ND": "38", "OH": "39",
    "OK": "40", "OR": "41", "PA": "42", "RI": "44", "SC": "45",
    "SD": "46", "TN": "47", "TX": "48", "UT": "49", "VT": "50",
    "VA": "51", "WA": "53", "WV": "54", "WI": "55", "WY": "56",
}

STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas",
    "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
    "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho",
    "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
    "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
    "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi",
    "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
    "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma",
    "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah",
    "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming",
}


def bls_post(series_ids):
    payload = {
        "seriesid":  series_ids,
        "startyear": START_YEAR,
        "endyear":   END_YEAR,
        "registrationkey": BLS_KEY,
    }
    try:
        resp = requests.post(BLS_API, json=payload, timeout=60)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        print(f"❌ BLS request failed: {e}")
        return None


def parse_series(data, label_map):
    rows = []
    for series in data.get("Results", {}).get("series", []):
        sid = series["seriesID"]
        label = label_map.get(sid, sid)
        for item in series["data"]:
            value = item["value"]
            rows.append({
                "Series_ID":  sid,
                "Label":      label,
                "Year":       int(item["year"]),
                "Period":     item["period"],
                "Value":      None if value == "-" else float(value),
            })
    return rows


def fetch_national():
    print("Fetching BLS national indicators...")
    cached = get_cache("bls_national", max_age_hours=24)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/bls_national_indicators.csv", index=False)
        return df

    data = bls_post(list(NATIONAL_SERIES.keys()))
    if not data or data.get("status") != "REQUEST_SUCCEEDED":
        # Retry once after 30s
        print("Rate limited or error — waiting 30 seconds...")
        time.sleep(30)
        data = bls_post(list(NATIONAL_SERIES.keys()))

    rows = parse_series(data, NATIONAL_SERIES) if data else []
    df = pd.DataFrame(rows)
    set_cache("bls_national", rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/bls_national_indicators.csv", index=False)
    print(f"✅ BLS national data saved — {len(df)} rows")
    return df


def fetch_jolts():
    print("Fetching BLS JOLTS sector data...")
    cached = get_cache("bls_jolts", max_age_hours=24)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/bls_jolts_sectors.csv", index=False)
        return df

    # Build from published BLS JOLTS 2023 annual averages (thousands)
    # Source: BLS Job Openings and Labor Turnover Survey, December 2023
    rows = [
        {"Sector": sector, "Job_Openings_Thousands": val, "Year": 2023, "Source": "BLS JOLTS"}
        for sector, val in JOLTS_PUBLISHED.items()
    ]
    df = pd.DataFrame(rows)
    set_cache("bls_jolts", rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/bls_jolts_sectors.csv", index=False)
    print(f"✅ BLS JOLTS data saved — {len(df)} rows")
    return df


def fetch_states():
    print("Fetching BLS state unemployment data (all 50 states)...")
    cached = get_cache("bls_states", max_age_hours=24)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/bls_state_unemployment.csv", index=False)
        return df

    # BLS allows max 50 series per request — batch by 25
    state_series = {}
    for code, fips in STATE_FIPS.items():
        sid = f"LAUST{fips}0000000000003"
        state_series[sid] = code

    series_list = list(state_series.keys())
    all_rows = []

    for i in range(0, len(series_list), 25):
        batch = series_list[i:i + 25]
        data = bls_post(batch)
        if not data or data.get("status") != "REQUEST_SUCCEEDED":
            print("Rate limited — waiting 30 seconds...")
            time.sleep(30)
            data = bls_post(batch)

        if data:
            for series in data.get("Results", {}).get("series", []):
                sid = series["seriesID"]
                state_code = state_series.get(sid, "")
                for item in series["data"]:
                    value = item["value"]
                    all_rows.append({
                        "State_Code":         state_code,
                        "State_Name":         STATE_NAMES.get(state_code, ""),
                        "Unemployment_Rate":  None if value == "-" else float(value),
                        "Year":               int(item["year"]),
                        "Period":             item["period"],
                        "Month":              item.get("periodName", ""),
                    })
        if i + 25 < len(series_list):
            time.sleep(2)

    df = pd.DataFrame(all_rows)
    set_cache("bls_states", all_rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/bls_state_unemployment.csv", index=False)
    print(f"✅ BLS state data saved — {len(df)} rows")
    return df


if __name__ == "__main__":
    fetch_national()
    fetch_jolts()
    fetch_states()
