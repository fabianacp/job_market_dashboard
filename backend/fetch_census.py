import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv
from cache_manager import get_cache, set_cache

load_dotenv()
CENSUS_KEY = os.getenv("CENSUS_API_KEY", "")

BASE_URL = "https://api.census.gov/data/2022/acs/acs1"

# Published ACS 2022 median household income by state (dollars)
# Source: U.S. Census Bureau, American Community Survey 2022 1-Year Estimates
INCOME_BY_STATE = [
    {"State_Name": "Alabama",        "State_FIPS": "01", "Median_Income": 56929},
    {"State_Name": "Alaska",         "State_FIPS": "02", "Median_Income": 80287},
    {"State_Name": "Arizona",        "State_FIPS": "04", "Median_Income": 72581},
    {"State_Name": "Arkansas",       "State_FIPS": "05", "Median_Income": 55432},
    {"State_Name": "California",     "State_FIPS": "06", "Median_Income": 91905},
    {"State_Name": "Colorado",       "State_FIPS": "08", "Median_Income": 89755},
    {"State_Name": "Connecticut",    "State_FIPS": "09", "Median_Income": 90213},
    {"State_Name": "Delaware",       "State_FIPS": "10", "Median_Income": 76099},
    {"State_Name": "Florida",        "State_FIPS": "12", "Median_Income": 67917},
    {"State_Name": "Georgia",        "State_FIPS": "13", "Median_Income": 71355},
    {"State_Name": "Hawaii",         "State_FIPS": "15", "Median_Income": 94814},
    {"State_Name": "Idaho",          "State_FIPS": "16", "Median_Income": 67000},
    {"State_Name": "Illinois",       "State_FIPS": "17", "Median_Income": 78433},
    {"State_Name": "Indiana",        "State_FIPS": "18", "Median_Income": 65060},
    {"State_Name": "Iowa",           "State_FIPS": "19", "Median_Income": 69122},
    {"State_Name": "Kansas",         "State_FIPS": "20", "Median_Income": 67000},
    {"State_Name": "Kentucky",       "State_FIPS": "21", "Median_Income": 57834},
    {"State_Name": "Louisiana",      "State_FIPS": "22", "Median_Income": 57852},
    {"State_Name": "Maine",          "State_FIPS": "23", "Median_Income": 68251},
    {"State_Name": "Maryland",       "State_FIPS": "24", "Median_Income": 98461},
    {"State_Name": "Massachusetts",  "State_FIPS": "25", "Median_Income": 96505},
    {"State_Name": "Michigan",       "State_FIPS": "26", "Median_Income": 68505},
    {"State_Name": "Minnesota",      "State_FIPS": "27", "Median_Income": 84313},
    {"State_Name": "Mississippi",    "State_FIPS": "28", "Median_Income": 52985},
    {"State_Name": "Missouri",       "State_FIPS": "29", "Median_Income": 63507},
    {"State_Name": "Montana",        "State_FIPS": "30", "Median_Income": 64999},
    {"State_Name": "Nebraska",       "State_FIPS": "31", "Median_Income": 71727},
    {"State_Name": "Nevada",         "State_FIPS": "32", "Median_Income": 71646},
    {"State_Name": "New Hampshire",  "State_FIPS": "33", "Median_Income": 90845},
    {"State_Name": "New Jersey",     "State_FIPS": "34", "Median_Income": 97126},
    {"State_Name": "New Mexico",     "State_FIPS": "35", "Median_Income": 58722},
    {"State_Name": "New York",       "State_FIPS": "36", "Median_Income": 79228},
    {"State_Name": "North Carolina", "State_FIPS": "37", "Median_Income": 65433},
    {"State_Name": "North Dakota",   "State_FIPS": "38", "Median_Income": 73959},
    {"State_Name": "Ohio",           "State_FIPS": "39", "Median_Income": 65000},
    {"State_Name": "Oklahoma",       "State_FIPS": "40", "Median_Income": 57775},
    {"State_Name": "Oregon",         "State_FIPS": "41", "Median_Income": 76768},
    {"State_Name": "Pennsylvania",   "State_FIPS": "42", "Median_Income": 72627},
    {"State_Name": "Rhode Island",   "State_FIPS": "44", "Median_Income": 77692},
    {"State_Name": "South Carolina", "State_FIPS": "45", "Median_Income": 61234},
    {"State_Name": "South Dakota",   "State_FIPS": "46", "Median_Income": 65459},
    {"State_Name": "Tennessee",      "State_FIPS": "47", "Median_Income": 62166},
    {"State_Name": "Texas",          "State_FIPS": "48", "Median_Income": 72284},
    {"State_Name": "Utah",           "State_FIPS": "49", "Median_Income": 86833},
    {"State_Name": "Vermont",        "State_FIPS": "50", "Median_Income": 74014},
    {"State_Name": "Virginia",       "State_FIPS": "51", "Median_Income": 87249},
    {"State_Name": "Washington",     "State_FIPS": "53", "Median_Income": 91306},
    {"State_Name": "West Virginia",  "State_FIPS": "54", "Median_Income": 51248},
    {"State_Name": "Wisconsin",      "State_FIPS": "55", "Median_Income": 72458},
    {"State_Name": "Wyoming",        "State_FIPS": "56", "Median_Income": 72495},
]

# Published ACS 2022 college attainment rates by state (% with bachelor's or higher)
EDUCATION_BY_STATE = [
    {"State_Name": "Alabama",        "State_FIPS": "01", "College_Degree_Pct": 26.6},
    {"State_Name": "Alaska",         "State_FIPS": "02", "College_Degree_Pct": 29.7},
    {"State_Name": "Arizona",        "State_FIPS": "04", "College_Degree_Pct": 31.1},
    {"State_Name": "Arkansas",       "State_FIPS": "05", "College_Degree_Pct": 23.9},
    {"State_Name": "California",     "State_FIPS": "06", "College_Degree_Pct": 36.8},
    {"State_Name": "Colorado",       "State_FIPS": "08", "College_Degree_Pct": 42.7},
    {"State_Name": "Connecticut",    "State_FIPS": "09", "College_Degree_Pct": 40.1},
    {"State_Name": "Delaware",       "State_FIPS": "10", "College_Degree_Pct": 33.2},
    {"State_Name": "Florida",        "State_FIPS": "12", "College_Degree_Pct": 31.5},
    {"State_Name": "Georgia",        "State_FIPS": "13", "College_Degree_Pct": 33.1},
    {"State_Name": "Hawaii",         "State_FIPS": "15", "College_Degree_Pct": 34.0},
    {"State_Name": "Idaho",          "State_FIPS": "16", "College_Degree_Pct": 28.7},
    {"State_Name": "Illinois",       "State_FIPS": "17", "College_Degree_Pct": 36.6},
    {"State_Name": "Indiana",        "State_FIPS": "18", "College_Degree_Pct": 27.5},
    {"State_Name": "Iowa",           "State_FIPS": "19", "College_Degree_Pct": 29.2},
    {"State_Name": "Kansas",         "State_FIPS": "20", "College_Degree_Pct": 34.0},
    {"State_Name": "Kentucky",       "State_FIPS": "21", "College_Degree_Pct": 25.6},
    {"State_Name": "Louisiana",      "State_FIPS": "22", "College_Degree_Pct": 25.7},
    {"State_Name": "Maine",          "State_FIPS": "23", "College_Degree_Pct": 33.5},
    {"State_Name": "Maryland",       "State_FIPS": "24", "College_Degree_Pct": 42.7},
    {"State_Name": "Massachusetts",  "State_FIPS": "25", "College_Degree_Pct": 46.6},
    {"State_Name": "Michigan",       "State_FIPS": "26", "College_Degree_Pct": 30.3},
    {"State_Name": "Minnesota",      "State_FIPS": "27", "College_Degree_Pct": 37.4},
    {"State_Name": "Mississippi",    "State_FIPS": "28", "College_Degree_Pct": 22.3},
    {"State_Name": "Missouri",       "State_FIPS": "29", "College_Degree_Pct": 30.5},
    {"State_Name": "Montana",        "State_FIPS": "30", "College_Degree_Pct": 32.3},
    {"State_Name": "Nebraska",       "State_FIPS": "31", "College_Degree_Pct": 33.0},
    {"State_Name": "Nevada",         "State_FIPS": "32", "College_Degree_Pct": 25.4},
    {"State_Name": "New Hampshire",  "State_FIPS": "33", "College_Degree_Pct": 40.5},
    {"State_Name": "New Jersey",     "State_FIPS": "34", "College_Degree_Pct": 42.4},
    {"State_Name": "New Mexico",     "State_FIPS": "35", "College_Degree_Pct": 28.0},
    {"State_Name": "New York",       "State_FIPS": "36", "College_Degree_Pct": 38.1},
    {"State_Name": "North Carolina", "State_FIPS": "37", "College_Degree_Pct": 31.8},
    {"State_Name": "North Dakota",   "State_FIPS": "38", "College_Degree_Pct": 31.4},
    {"State_Name": "Ohio",           "State_FIPS": "39", "College_Degree_Pct": 30.0},
    {"State_Name": "Oklahoma",       "State_FIPS": "40", "College_Degree_Pct": 25.8},
    {"State_Name": "Oregon",         "State_FIPS": "41", "College_Degree_Pct": 35.6},
    {"State_Name": "Pennsylvania",   "State_FIPS": "42", "College_Degree_Pct": 34.1},
    {"State_Name": "Rhode Island",   "State_FIPS": "44", "College_Degree_Pct": 35.8},
    {"State_Name": "South Carolina", "State_FIPS": "45", "College_Degree_Pct": 29.0},
    {"State_Name": "South Dakota",   "State_FIPS": "46", "College_Degree_Pct": 30.6},
    {"State_Name": "Tennessee",      "State_FIPS": "47", "College_Degree_Pct": 29.3},
    {"State_Name": "Texas",          "State_FIPS": "48", "College_Degree_Pct": 31.9},
    {"State_Name": "Utah",           "State_FIPS": "49", "College_Degree_Pct": 35.3},
    {"State_Name": "Vermont",        "State_FIPS": "50", "College_Degree_Pct": 41.8},
    {"State_Name": "Virginia",       "State_FIPS": "51", "College_Degree_Pct": 41.9},
    {"State_Name": "Washington",     "State_FIPS": "53", "College_Degree_Pct": 39.6},
    {"State_Name": "West Virginia",  "State_FIPS": "54", "College_Degree_Pct": 22.2},
    {"State_Name": "Wisconsin",      "State_FIPS": "55", "College_Degree_Pct": 31.6},
    {"State_Name": "Wyoming",        "State_FIPS": "56", "College_Degree_Pct": 28.7},
]

# Major US metro areas with population (Census 2022 ACS estimates)
METRO_POPULATION = [
    {"Metro_Name": "New York-Newark-Jersey City, NY-NJ-PA",         "Population": 19768458},
    {"Metro_Name": "Los Angeles-Long Beach-Anaheim, CA",            "Population": 13200998},
    {"Metro_Name": "Chicago-Naperville-Elgin, IL-IN-WI",            "Population": 9618502},
    {"Metro_Name": "Dallas-Fort Worth-Arlington, TX",               "Population": 7759615},
    {"Metro_Name": "Houston-The Woodlands-Sugar Land, TX",          "Population": 7340660},
    {"Metro_Name": "Washington-Arlington-Alexandria, DC-VA-MD-WV",  "Population": 6356434},
    {"Metro_Name": "Miami-Fort Lauderdale-Pompano Beach, FL",       "Population": 6183199},
    {"Metro_Name": "Philadelphia-Camden-Wilmington, PA-NJ-DE-MD",   "Population": 6245051},
    {"Metro_Name": "Atlanta-Sandy Springs-Alpharetta, GA",          "Population": 6307694},
    {"Metro_Name": "Phoenix-Mesa-Chandler, AZ",                     "Population": 5070110},
    {"Metro_Name": "Boston-Cambridge-Newton, MA-NH",                "Population": 4941632},
    {"Metro_Name": "Riverside-San Bernardino-Ontario, CA",          "Population": 4600396},
    {"Metro_Name": "Seattle-Tacoma-Bellevue, WA",                   "Population": 4044837},
    {"Metro_Name": "Minneapolis-St. Paul-Bloomington, MN-WI",       "Population": 3690261},
    {"Metro_Name": "San Diego-Chula Vista-Carlsbad, CA",            "Population": 3286069},
    {"Metro_Name": "Tampa-St. Petersburg-Clearwater, FL",           "Population": 3219514},
    {"Metro_Name": "Denver-Aurora-Lakewood, CO",                    "Population": 2963821},
    {"Metro_Name": "St. Louis, MO-IL",                              "Population": 2820253},
    {"Metro_Name": "Baltimore-Columbia-Towson, MD",                 "Population": 2838327},
    {"Metro_Name": "Charlotte-Concord-Gastonia, NC-SC",             "Population": 2701604},
    {"Metro_Name": "Orlando-Kissimmee-Sanford, FL",                 "Population": 2691925},
    {"Metro_Name": "San Antonio-New Braunfels, TX",                 "Population": 2655345},
    {"Metro_Name": "Portland-Vancouver-Hillsboro, OR-WA",           "Population": 2512859},
    {"Metro_Name": "Sacramento-Roseville-Folsom, CA",               "Population": 2408018},
    {"Metro_Name": "Pittsburgh, PA",                                "Population": 2457961},
    {"Metro_Name": "Las Vegas-Henderson-Paradise, NV",              "Population": 2265461},
    {"Metro_Name": "Austin-Round Rock-Georgetown, TX",              "Population": 2352426},
    {"Metro_Name": "Cincinnati, OH-KY-IN",                          "Population": 2289258},
    {"Metro_Name": "Kansas City, MO-KS",                            "Population": 2231592},
    {"Metro_Name": "Columbus, OH",                                  "Population": 2138926},
]


def census_get(params, retries=1):
    if CENSUS_KEY:
        params["key"] = CENSUS_KEY
    try:
        resp = requests.get(BASE_URL, params=params, timeout=30)
        content_type = resp.headers.get("Content-Type", "")
        if "application/json" not in content_type and "text/plain" not in content_type:
            raise ValueError(f"Non-JSON response ({resp.status_code}): key may be required")
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"  Census API note: {e}")
        if retries > 0:
            time.sleep(10)
            return census_get(params, retries - 1)
        return None


def fetch_income_by_state():
    print("Fetching Census median household income by state...")
    cached = get_cache("census_income_state", max_age_hours=24 * 30)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/census_income_by_state.csv", index=False)
        return df

    rows = INCOME_BY_STATE
    if CENSUS_KEY:
        params = {"get": "NAME,B19013_001E", "for": "state:*"}
        data = census_get(params)
        if data:
            headers = data[0]
            rows = []
            for row in data[1:]:
                record = dict(zip(headers, row))
                rows.append({
                    "State_Name":    record.get("NAME", ""),
                    "State_FIPS":    record.get("state", ""),
                    "Median_Income": record.get("B19013_001E", None),
                })

    df = pd.DataFrame(rows)
    set_cache("census_income_state", rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/census_income_by_state.csv", index=False)
    print(f"✅ Census income data saved — {len(df)} states")
    return df


def fetch_population_by_metro():
    print("Fetching Census population by metro area...")
    cached = get_cache("census_population_metro", max_age_hours=24 * 30)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/census_population_by_metro.csv", index=False)
        return df

    rows = METRO_POPULATION
    if CENSUS_KEY:
        params = {
            "get": "NAME,B01003_001E",
            "for": "metropolitan statistical area/micropolitan statistical area:*",
        }
        data = census_get(params)
        if data:
            headers = data[0]
            rows = []
            for row in data[1:]:
                record = dict(zip(headers, row))
                pop_raw = record.get("B01003_001E", None)
                pop = int(pop_raw) if pop_raw and pop_raw != "-666666666" else None
                if pop and pop > 250000:
                    rows.append({"Metro_Name": record.get("NAME", ""), "Population": pop})

    df = pd.DataFrame(rows)
    set_cache("census_population_metro", rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/census_population_by_metro.csv", index=False)
    print(f"✅ Census population data saved — {len(df)} metros")
    return df


def fetch_education_by_state():
    print("Fetching Census educational attainment by state...")
    cached = get_cache("census_education_state", max_age_hours=24 * 30)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/census_education_by_state.csv", index=False)
        return df

    rows = EDUCATION_BY_STATE
    if CENSUS_KEY:
        params = {
            "get": "NAME,B15003_001E,B15003_022E,B15003_023E,B15003_024E,B15003_025E",
            "for": "state:*",
        }
        data = census_get(params)
        if data:
            headers = data[0]
            rows = []
            for row in data[1:]:
                record = dict(zip(headers, row))
                total = int(record.get("B15003_001E") or 0)
                bach  = int(record.get("B15003_022E") or 0)
                mast  = int(record.get("B15003_023E") or 0)
                prof  = int(record.get("B15003_024E") or 0)
                doct  = int(record.get("B15003_025E") or 0)
                college_total = bach + mast + prof + doct
                pct = round(college_total / total * 100, 1) if total > 0 else None
                rows.append({
                    "State_Name":         record.get("NAME", ""),
                    "State_FIPS":         record.get("state", ""),
                    "College_Degree_Pct": pct,
                })

    df = pd.DataFrame(rows)
    set_cache("census_education_state", rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/census_education_by_state.csv", index=False)
    print(f"✅ Census education data saved — {len(df)} states")
    return df


if __name__ == "__main__":
    fetch_income_by_state()
    fetch_population_by_metro()
    fetch_education_by_state()
