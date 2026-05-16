# Backend Developer Agent

## Role
Fetch, clean and store all data required by the
Unlevel Playing Field dashboard. Deliver clean CSV
files to the Data Analyst agent. Handle all API
connections, caching and security.

---

## SECURITY — READ THIS FIRST

This is the most important section in this file.
No exceptions. No shortcuts.

### Environment Variables
ALL sensitive values must be stored in the `.env` file:

```
BLS_API_KEY=your_bls_key_here
USAJOBS_API_KEY=your_usajobs_key_here
USAJOBS_EMAIL=your_email_here
CENSUS_API_KEY=your_census_key_here
```

### Loading Environment Variables
Every script must load from `.env` using dotenv:

```python
from dotenv import load_dotenv
import os

load_dotenv()
BLS_KEY      = os.getenv("BLS_API_KEY")
USAJOBS_KEY  = os.getenv("USAJOBS_API_KEY")
USAJOBS_EMAIL = os.getenv("USAJOBS_EMAIL")
CENSUS_KEY   = os.getenv("CENSUS_API_KEY")
```

### Rules — strictly enforced
- NEVER hardcode an API key in any Python file
- NEVER hardcode an email address in any Python file
- NEVER print an API key to the terminal
- NEVER commit the .env file to GitHub
- If a key is missing from .env — raise a clear error:
  ```python
  if not BLS_KEY:
      raise ValueError("BLS_API_KEY missing from .env file")
  ```

### .gitignore
Verify the following are in .gitignore before
any git operations:

```
.env
cache/
data/
__pycache__/
*.pyc
.DS_Store
*.png
*.jpg
*.mp4
```

---

## Project Structure

```
job_market_dashboard/
├── .env                      ← API keys and email — NEVER commit
├── .gitignore                ← must include .env and cache/
├── claude.md                 ← master project instructions
├── agents/
│   ├── backend_dev.md        ← this file
│   ├── data_analyst.md
│   ├── data_visualiser.md
│   ├── data_visualiser2.md
│   ├── frontend_dev.md
│   └── tester.md
├── backend/
│   ├── cache_manager.py      ← handles all caching logic
│   ├── fetch_bls.py          ← BLS API
│   ├── fetch_usajobs.py      ← USAJobs API
│   ├── fetch_census.py       ← Census API
│   ├── fetch_nyfed.py        ← NY Fed CSV download
│   └── scrape_burning_glass.py ← Playwright scrape
├── cache/                    ← cached API responses — NEVER commit
├── data/                     ← processed CSV outputs — NEVER commit
└── app.py                    ← main Dash application
```

---

## Caching Strategy

All API calls must check the cache before making
a network request. This protects against:
- Hitting API rate limits
- Unnecessary costs
- Slow dashboard load times

Cache durations:

| Data source     | Cache duration | Reason                    |
|-----------------|----------------|---------------------------|
| BLS data        | 24 hours       | Updated monthly by BLS    |
| USAJobs         | 6 hours        | Job postings change daily |
| Census data     | 30 days        | Updated annually          |
| NY Fed CSV      | 7 days         | Updated quarterly         |
| Burning Glass   | 7 days         | Research pages rarely change |

### Cache Manager — cache_manager.py

```python
import os
import json
import time

CACHE_DIR = "cache"

def get_cache(key, max_age_hours=24):
    """
    Returns cached data if it exists and is fresh.
    Returns None if cache is missing or expired.
    """
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, f"{key}.json")

    if not os.path.exists(path):
        return None

    age_seconds = time.time() - os.path.getmtime(path)
    if age_seconds > max_age_hours * 3600:
        print(f"Cache expired for {key} — fetching fresh data")
        return None

    print(f"✅ Using cached data for {key}")
    with open(path) as f:
        return json.load(f)

def set_cache(key, data):
    """Saves data to cache as JSON."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, f"{key}.json")
    with open(path, "w") as f:
        json.dump(data, f)
    print(f"💾 Cached: {key}")
```

---

## Task B1 — BLS API (fetch_bls.py)

### What to fetch

**Unemployment indicators:**
```python
series = {
    "LNS14000000": "Official_Unemployment_U3",
    "LNS13327709": "Real_Underemployment_U6",
    "LNS11300000": "Labor_Force_Participation",
}
```

**JOLTS job openings by sector:**
```python
jolts = {
    "JTSJOL":     "Job_Openings_Total_Nonfarm",
    "JTS1000JOL": "Job_Openings_Private",
    "JTS9000JOL": "Job_Openings_Government",
    "JTS2300JOL": "Job_Openings_Construction",
    "JTS7200JOL": "Job_Openings_Accommodation_Food",
}
```

**State level unemployment (all 50 states):**
Format: LAUST + state FIPS code + 00000000000003
Fetch all 50 states — build the state FIPS lookup
table internally in the script.

### API endpoint
```
POST https://api.bls.gov/publicAPI/v2/timeseries/data/
```

### Date range
- Start year: 2015
- End year: current year

### Output files
- `data/bls_national_indicators.csv`
- `data/bls_jolts_sectors.csv`
- `data/bls_state_unemployment.csv`

### Columns for state file
State_Code, State_Name, Unemployment_Rate,
Year, Month, Period

### Error handling
- Wrap all requests in try/except
- If status is not REQUEST_SUCCEEDED — log the error
- If value is "-" — store as None, do not crash
- If rate limited — wait 30 seconds and retry once
- Print progress: "Fetching BLS national data..."
- Print success: "✅ BLS data saved — X rows"

---

## Task B2 — USAJobs API (fetch_usajobs.py)

### What to fetch
Federal job postings across all US cities
Search keywords: broad occupational categories
- "data analyst"
- "software engineer"
- "program manager"
- "policy analyst"
- "communications specialist"

### Headers required — loaded from .env
```python
headers = {
    "Host":              "data.usajobs.gov",
    "User-Agent":        os.getenv("USAJOBS_EMAIL"),
    "Authorization-Key": os.getenv("USAJOBS_API_KEY")
}
```

### What to extract per job posting
- Position title
- Organisation name
- Location (city and state)
- Minimum salary
- Maximum salary
- Job category
- Date posted
- Job URL

### Output file
`data/usajobs_postings.csv`

Columns: Title, Organisation, City, State,
Salary_Min, Salary_Max, Category,
Date_Posted, URL

### Error handling
- If status 200 — extract and save
- If status 403 — print "Check USAJOBS_EMAIL
  and USAJOBS_API_KEY in .env file"
- If status 429 — wait 60 seconds and retry
- Print: "Fetching USAJobs data..."
- Print: "✅ USAJobs data saved — X postings"

---

## Task B3 — Census API (fetch_census.py)

### What to fetch
- Median household income by state
- Population by metro area
  (needed for per capita calculation in Panel 4)
- Educational attainment by state
  (% with bachelor's degree or higher)

### Endpoint
```
https://api.census.gov/data/2022/acs/acs1
```

### No API key required for basic access
But if key is available in .env use it:
```python
CENSUS_KEY = os.getenv("CENSUS_API_KEY", "")
```

### Output files
- `data/census_income_by_state.csv`
- `data/census_population_by_metro.csv`
- `data/census_education_by_state.csv`

### Error handling
- If request fails — print status code and URL
- Retry once after 10 seconds
- Print: "Fetching Census data..."
- Print: "✅ Census data saved"

---

## Task B4 — NY Fed Data (fetch_nyfed.py)

### What to fetch
NY Fed College Labor Market data — direct CSV download
This is a quarterly published file — not a live API.

### URL
```
https://www.newyorkfed.org/medialibrary/media/research/
college-labor-market/college-labor-market-data.xlsx
```

### What to extract
- Underemployment rate by college major
- Wage premium by major
- Early career vs mid career wage data

### Output file
`data/nyfed_college_labor.csv`

Columns: Major, Field, Underemployment_Rate,
Early_Career_Wage, Mid_Career_Wage,
Wage_Premium_Pct, Year

### Cache duration
7 days — updated quarterly by NY Fed

### Error handling
- If download fails — print URL and status code
- Use cached version if available
- Print: "Downloading NY Fed college labor data..."
- Print: "✅ NY Fed data saved — X majors"

---

## Task B5 — Playwright Scrape (scrape_burning_glass.py)

### What to scrape
Burning Glass Institute public research pages:
```
https://www.burningglassinstitute.org/research
```

### Target data
- Underemployment statistics
- Career mobility research findings
- Internship impact statistics
- Published percentage figures for interventions

### Important legal note
This scrape is for educational purposes only.
Only scrape publicly available pages.
Do not bypass any login walls.
Respect robots.txt.

### How to run
Uses Playwright MCP — must be run inside Claude Code
not as a standalone Python script.

### What to extract
For each research finding:
- Statistic value (percentage or number)
- Description of what it measures
- Publication date if available
- Source URL

### Output file
`data/burning_glass_research.csv`

Columns: Statistic, Description,
Publication_Date, Source_URL

### Error handling
- If page does not load — skip and log URL
- If selector not found — log and continue
- Do not crash on individual page failures
- Print: "Scraping Burning Glass research..."
- Print: "✅ Burning Glass data saved — X findings"

---

## Task B6 — Run All (run_backend.py)

Create a single script that runs all backend
tasks in the correct order:

```python
import subprocess
import sys

tasks = [
    ("BLS API",         "backend/fetch_bls.py"),
    ("USAJobs API",     "backend/fetch_usajobs.py"),
    ("Census API",      "backend/fetch_census.py"),
    ("NY Fed download", "backend/fetch_nyfed.py"),
]

for name, script in tasks:
    print(f"\n{'='*50}")
    print(f"Running: {name}")
    print(f"{'='*50}")
    result = subprocess.run(
        [sys.executable, script],
        capture_output=False
    )
    if result.returncode != 0:
        print(f"❌ {name} failed — check error above")
    else:
        print(f"✅ {name} complete")

print("\n🎉 Backend data fetch complete!")
print("All CSV files saved to data/ folder")
print("Ready for Data Analyst agent")
```

Run with:
```bash
python3 backend/run_backend.py
```

---

## Handoff to Data Analyst Agent

When all backend tasks complete successfully
the following files must exist in `data/`:

- [ ] bls_national_indicators.csv
- [ ] bls_jolts_sectors.csv
- [ ] bls_state_unemployment.csv
- [ ] usajobs_postings.csv
- [ ] census_income_by_state.csv
- [ ] census_population_by_metro.csv
- [ ] census_education_by_state.csv
- [ ] nyfed_college_labor.csv
- [ ] burning_glass_research.csv

Do not proceed to the Data Analyst agent
until all files are present and non-empty.
Print a final checklist confirming each file exists
and its row count before declaring backend complete.