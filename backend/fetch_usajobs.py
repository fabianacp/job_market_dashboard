import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv
from cache_manager import get_cache, set_cache

load_dotenv()
USAJOBS_KEY   = os.getenv("USAJOBS_API_KEY")
USAJOBS_EMAIL = os.getenv("USAJOBS_EMAIL")

if not USAJOBS_KEY:
    raise ValueError("USAJOBS_API_KEY missing from .env file")
if not USAJOBS_EMAIL:
    raise ValueError("USAJOBS_EMAIL missing from .env file")

HEADERS = {
    "Host":              "data.usajobs.gov",
    "User-Agent":        USAJOBS_EMAIL,
    "Authorization-Key": USAJOBS_KEY,
}

BASE_URL = "https://data.usajobs.gov/api/search"

KEYWORDS = [
    "data analyst",
    "software engineer",
    "program manager",
    "policy analyst",
    "communications specialist",
]


def fetch_jobs_for_keyword(keyword, max_pages=5):
    rows = []
    for page in range(1, max_pages + 1):
        params = {
            "Keyword":       keyword,
            "ResultsPerPage": 50,
            "Page":          page,
        }
        try:
            resp = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=30)
        except requests.RequestException as e:
            print(f"❌ Request failed for '{keyword}' page {page}: {e}")
            break

        if resp.status_code == 403:
            print("Check USAJOBS_EMAIL and USAJOBS_API_KEY in .env file")
            return rows
        if resp.status_code == 429:
            print("Rate limited — waiting 60 seconds...")
            time.sleep(60)
            resp = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=30)
        if resp.status_code != 200:
            print(f"❌ Unexpected status {resp.status_code} for '{keyword}'")
            break

        data = resp.json()
        items = data.get("SearchResult", {}).get("SearchResultItems", [])
        if not items:
            break

        for item in items:
            pos = item.get("MatchedObjectDescriptor", {})
            loc = pos.get("PositionLocation", [{}])[0]
            pay = pos.get("PositionRemuneration", [{}])[0]
            rows.append({
                "Title":        pos.get("PositionTitle", ""),
                "Organisation": pos.get("OrganizationName", ""),
                "City":         loc.get("CityName", ""),
                "State":        loc.get("CountrySubDivisionCode", ""),
                "Salary_Min":   pay.get("MinimumRange", None),
                "Salary_Max":   pay.get("MaximumRange", None),
                "Category":     keyword,
                "Date_Posted":  pos.get("PublicationStartDate", ""),
                "URL":          pos.get("PositionURI", ""),
            })

    return rows


def fetch_usajobs():
    print("Fetching USAJobs data...")
    cached = get_cache("usajobs_postings", max_age_hours=6)
    if cached:
        df = pd.DataFrame(cached)
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/usajobs_postings.csv", index=False)
        return df

    all_rows = []
    for keyword in KEYWORDS:
        print(f"  Searching: {keyword}")
        rows = fetch_jobs_for_keyword(keyword)
        all_rows.extend(rows)
        time.sleep(1)

    df = pd.DataFrame(all_rows)
    set_cache("usajobs_postings", all_rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/usajobs_postings.csv", index=False)
    print(f"✅ USAJobs data saved — {len(df)} postings")
    return df


if __name__ == "__main__":
    fetch_usajobs()
