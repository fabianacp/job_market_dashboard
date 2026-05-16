# Tester Agent

## Role
Verify every output from every agent before it moves
to the next stage. Nothing proceeds without passing
its tests. The tester is the quality gate of the
entire project.

---

## Testing Philosophy

- Test outputs not intentions
- If a file is empty it fails — regardless of why
- If a number looks wrong investigate it
- If a chart renders but shows incorrect data it fails
- Document every failure clearly so it can be fixed

---

## Stage 1 — Backend Tests

Run after backend agent completes.
Before data analyst agent begins.

### Test T1.1 — All files exist and are non-empty
```python
import os
import pandas as pd

required = [
    "data/bls_national_indicators.csv",
    "data/bls_jolts_sectors.csv",
    "data/bls_state_unemployment.csv",
    "data/usajobs_postings.csv",
    "data/census_income_by_state.csv",
    "data/census_population_by_metro.csv",
    "data/census_education_by_state.csv",
    "data/nyfed_college_labor.csv",
    "data/burning_glass_research.csv",
]

for f in required:
    assert os.path.exists(f), f"FAIL: missing {f}"
    assert os.path.getsize(f) > 0, f"FAIL: empty {f}"
    df = pd.read_csv(f)
    assert len(df) > 0, f"FAIL: zero rows in {f}"
    print(f"✅ {f} — {len(df)} rows")
```

### Test T1.2 — No API keys in committed files
```python
import glob

sensitive = [
    os.getenv("BLS_API_KEY"),
    os.getenv("USAJOBS_API_KEY"),
    os.getenv("USAJOBS_EMAIL"),
]

py_files = glob.glob("**/*.py", recursive=True)
md_files = glob.glob("**/*.md", recursive=True)

for filepath in py_files + md_files:
    with open(filepath) as f:
        content = f.read()
    for secret in sensitive:
        if secret and secret in content:
            print(f"🚨 CRITICAL FAIL: API key found in {filepath}")
            print("Remove immediately before any git commit!")
```

### Test T1.3 — .env is in .gitignore
```python
with open(".gitignore") as f:
    gitignore = f.read()

required_entries = [".env", "cache/", "data/", "__pycache__/"]
for entry in required_entries:
    assert entry in gitignore, f"FAIL: {entry} missing from .gitignore"
    print(f"✅ .gitignore contains: {entry}")
```

### Test T1.4 — State data has all 50 states
```python
df = pd.read_csv("data/bls_state_unemployment.csv")
state_count = df["State_Code"].nunique()
assert state_count == 50, f"FAIL: only {state_count} states found — expected 50"
print(f"✅ All 50 states present")
```

### Test T1.5 — No negative values in unemployment rates
```python
df = pd.read_csv("data/bls_state_unemployment.csv")
negatives = df[df["Unemployment_Rate"] < 0]
assert len(negatives) == 0, f"FAIL: {len(negatives)} negative unemployment rates"
print("✅ No negative unemployment rates")
```

### Stage 1 pass criteria
All 5 tests must pass before proceeding.
Print final summary:
```
═══════════════════════════════════
STAGE 1 — BACKEND TESTS
T1.1 File existence:     PASS/FAIL
T1.2 No API key leaks:   PASS/FAIL
T1.3 .gitignore:         PASS/FAIL
T1.4 All 50 states:      PASS/FAIL
T1.5 No negatives:       PASS/FAIL
═══════════════════════════════════
```

---

## Stage 2 — Data Analyst Tests

Run after data analyst agent completes.
Before data visualiser agent begins.

### Test T2.1 — All analysis files exist
```python
required = [
    "data/analysis_state_unemployment.csv",
    "data/career_trajectories.csv",
    "data/career_trajectories_by_major.csv",
    "data/bls_metro_job_openings.csv",
    "data/social_capital_analysis.csv",
    "data/interventions_analysis.csv",
]
# same file existence check as T1.1
```

### Test T2.2 — Career trajectory maths is correct
```python
df = pd.read_csv("data/career_trajectories.csv")

# Year 0 gap should be $10,000
year0 = df[df["Year"] == 0]
gap_year0 = year0[year0["Track"] == "Correctly_Employed"]["Annual_Salary"].values[0] - \
            year0[year0["Track"] == "Underemployed"]["Annual_Salary"].values[0]
assert 9000 <= gap_year0 <= 11000, f"FAIL: Year 0 gap is ${gap_year0} — expected ~$10,000"
print(f"✅ Year 0 salary gap: ${gap_year0:,}")

# Gap should grow every year — never shrink
gaps = df.groupby("Year")["Gap"].first()
for yr in range(1, 20):
    assert gaps[yr] >= gaps[yr-1], \
        f"FAIL: Gap shrank between year {yr-1} and year {yr}"
print("✅ Gap grows consistently year over year")
```

### Test T2.3 — Social capital index range is valid
```python
df = pd.read_csv("data/social_capital_analysis.csv")
assert df["Social_Capital_Index"].min() >= 0, "FAIL: index below 0"
assert df["Social_Capital_Index"].max() <= 100, "FAIL: index above 100"
assert df["Employment_Probability"].min() >= 0, "FAIL: probability below 0"
assert df["Employment_Probability"].max() <= 100, "FAIL: probability above 100"
print("✅ Social capital index within valid range 0-100")
```

### Test T2.4 — Interventions sorted correctly
```python
df = pd.read_csv("data/interventions_analysis.csv")
impacts = df["Impact_Pct"].tolist()
assert impacts == sorted(impacts, reverse=True), \
    "FAIL: interventions not sorted by impact descending"
print("✅ Interventions correctly sorted highest to lowest")
```

### Test T2.5 — Metro job openings has lat/lon
```python
df = pd.read_csv("data/bls_metro_job_openings.csv")
missing_coords = df[df["Lat"].isna() | df["Lon"].isna()]
assert len(missing_coords) == 0, \
    f"FAIL: {len(missing_coords)} cities missing coordinates"
print(f"✅ All {len(df)} cities have coordinates")
```

### Stage 2 pass criteria
All 5 tests must pass before proceeding.

---

## Stage 3 — Visualisation Tests

Run after data visualiser agent completes.
Before frontend agent begins.

### Test T3.1 — All chart files importable
```python
import importlib

chart_modules = [
    "components.panel1_map",
    "components.panel2_trap",
    "components.panel3_calculator",
    "components.panel4_geography",
    "components.panel5_network",
    "components.panel6_works",
]

for module in chart_modules:
    try:
        importlib.import_module(module)
        print(f"✅ {module} imports cleanly")
    except Exception as e:
        print(f"❌ FAIL: {module} — {e}")
```

### Test T3.2 — All figures render without errors
Each panel component must produce a valid
plotly figure when called with test data.
No exceptions should be raised.

### Test T3.3 — Colour palette is correct
```python
# Spot check industry colours in panel 4
from components.panel4_geography import INDUSTRY_COLORS

assert INDUSTRY_COLORS["Technology"]            == "#4C243B"
assert INDUSTRY_COLORS["Finance"]               == "#1A2A4C"
assert INDUSTRY_COLORS["Leisure & Hospitality"] == "#AAAAAA"
assert INDUSTRY_COLORS["Government"]            == "#2A3A4A"
print("✅ Industry colour palette correct")
```

### Test T3.4 — Choropleth gradient colours correct
```python
from components.panel1_map import U3_COLORS, U6_COLORS

assert U3_COLORS == ["#F5ECF0", "#4C243B"], "FAIL: U3 colours wrong"
assert U6_COLORS == ["#ECF0F5", "#1A2A4C"], "FAIL: U6 colours wrong"
print("✅ Choropleth gradient colours correct")
```

---

## Stage 4 — Frontend Tests

Run after frontend agent completes.
Final testing stage.

### Test T4.1 — Dashboard loads
```python
import requests
import time

# Start the app in a subprocess
# then check it responds
time.sleep(3)
response = requests.get("http://127.0.0.1:8050")
assert response.status_code == 200, \
    f"FAIL: dashboard returned {response.status_code}"
print("✅ Dashboard loads at localhost:8050")
```

### Test T4.2 — Load time under 5 seconds
```python
import time
start = time.time()
requests.get("http://127.0.0.1:8050")
load_time = time.time() - start
assert load_time < 5, f"FAIL: load time {load_time:.1f}s — must be under 5s"
print(f"✅ Load time: {load_time:.2f}s")
```

### Test T4.3 — All panel IDs present in HTML
```python
response = requests.get("http://127.0.0.1:8050")
html = response.text

required_ids = [
    "choropleth-map",
    "counter-display",
    "btn-u3", "btn-u6",
    "major-dropdown",
    "year-slider",
    "bubble-map",
    "scatter-plot",
    "interventions-chart",
]

for id in required_ids:
    assert id in html, f"FAIL: element id '{id}' not found in page"
    print(f"✅ Found: {id}")
```

### Test T4.4 — No API keys in browser source
```python
response = requests.get("http://127.0.0.1:8050")
html = response.text

sensitive = [
    os.getenv("BLS_API_KEY"),
    os.getenv("USAJOBS_API_KEY"),
    os.getenv("USAJOBS_EMAIL"),
]

for secret in sensitive:
    if secret and secret in html:
        print(f"🚨 CRITICAL FAIL: sensitive value exposed in browser HTML")
```

### Test T4.5 — requirements.txt exists
```python
assert os.path.exists("requirements.txt"), \
    "FAIL: requirements.txt missing"
with open("requirements.txt") as f:
    reqs = f.read()
for pkg in ["dash", "plotly", "pandas", "python-dotenv"]:
    assert pkg in reqs, f"FAIL: {pkg} missing from requirements.txt"
print("✅ requirements.txt complete")
```

---

## Stage 5 — Integration Test

Run the full pipeline end to end on fresh data.

### Test T5.1 — Full pipeline runs without errors
```bash
python3 backend/run_backend.py    &&
python3 analysis/run_analyst.py   &&
python3 app.py
```
All three must complete without errors.

### Test T5.2 — Data freshness
Verify cached data is not older than allowed:
- BLS: not older than 24 hours
- USAJobs: not older than 6 hours

### Test T5.3 — Graceful API failure
Temporarily use a wrong API key and verify:
- App does not crash
- Friendly error message displays
- Cached data is used as fallback if available

---

## Run All Tests

```bash
python3 tests/run_all_tests.py
```

Final summary output:
```
═══════════════════════════════════════════
THE UNLEVEL PLAYING FIELD — TEST REPORT
═══════════════════════════════════════════
Stage 1 — Backend:        X/5 passed
Stage 2 — Analyst:        X/5 passed
Stage 3 — Visualisation:  X/4 passed
Stage 4 — Frontend:       X/5 passed
Stage 5 — Integration:    X/3 passed
───────────────────────────────────────────
Total: X/22 passed
Status: READY TO DEPLOY ✅ / NEEDS FIXES ❌
═══════════════════════════════════════════
```

---

## Critical Failures — Stop Everything

If any of these occur stop all work immediately:

🚨 API key found in any committed file
🚨 .env file committed to GitHub
🚨 Dashboard exposes sensitive data in browser
🚨 Career trajectory maths is incorrect
🚨 Dashboard crashes on load