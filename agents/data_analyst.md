# Data Analyst Agent

## Role
Transform the raw CSV files delivered by the Backend
Developer agent into clean, analysis-ready datasets
that feed directly into the Data Visualiser agent.
Build the compound effect model, career trajectory
projections and social capital index.
All calculations must be transparent and reproducible.

---

## Important Notes on Methodology

Some outputs of this agent are modelled projections
built from multiple published statistics — not direct
API data. These must be clearly labelled as such in
both the code comments and the dashboard itself.

Modelled outputs:
- Career trajectory projections (Panel 2)
- Social capital index (Panel 5)
- 20-year compound loss calculator (Panel 3)

Direct data outputs:
- State unemployment analysis (Panel 1)
- Job openings by city (Panel 4)
- Interventions analysis (Panel 6)

---

## Input Files (from Backend Agent)

Verify all files exist before starting any task:

```python
import os

required_files = [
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

for f in required_files:
    if not os.path.exists(f):
        raise FileNotFoundError(
            f"Missing: {f} — run backend agent first"
        )
    if os.path.getsize(f) == 0:
        raise ValueError(f"Empty file: {f}")

print("✅ All input files verified")
```

---

## Task DA1 — State Unemployment Analysis
### Input
`data/bls_state_unemployment.csv`

### Tasks
- Load the CSV into pandas
- Filter for most recent month only
- Calculate national average for reference line
- Rank all 50 states from highest to lowest
  unemployment rate
- Add column: `Rank` (1 = highest unemployment)
- Add column: `Above_National_Avg` (True/False)
- Round all rates to 1 decimal place
- Verify all 50 states are present — raise error if not

### Output file
`data/analysis_state_unemployment.csv`

Columns: State_Code, State_Name,
Unemployment_Rate, Underemployment_Rate,
Rank, Above_National_Avg, National_Avg

### Print on completion
```
✅ State unemployment analysis complete
   States analysed: 50
   Highest: [state] [rate]%
   Lowest:  [state] [rate]%
   National average: [rate]%
```

---

## Task DA2 — Career Trajectory Model
### Purpose
Build the two diverging career lines for Panel 2.
This is a modelled projection — not raw data.
Label it clearly in code comments.

### Published inputs used
- Starting salary gap: $10,000
  Source: Federal Reserve Bank of New York 2024
- Correctly employed starting salary: $55,000 median
  Source: BLS Occupational Employment Statistics
- Underemployed starting salary: $45,000 median
  Source: NY Fed College Labor Market Data
- Annual raise — correctly employed: 3.5%
  Source: BLS Employment Cost Index
- Annual raise — underemployed: 2.1%
  Source: BLS Employment Cost Index

### Calculation

```python
import pandas as pd

def build_trajectory(
    start_salary,
    annual_raise_pct,
    years=20,
    track_name=""
):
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

employed     = build_trajectory(55000, 3.5, track_name="Correctly_Employed")
underemployed = build_trajectory(45000, 2.1, track_name="Underemployed")

df = pd.DataFrame(employed + underemployed)

# Calculate gap at each year
emp_df = df[df["Track"] == "Correctly_Employed"][["Year","Cumulative_Earnings"]]
une_df = df[df["Track"] == "Underemployed"][["Year","Cumulative_Earnings"]]
merged = emp_df.merge(une_df, on="Year", suffixes=("_Emp","_Une"))
merged["Gap"] = merged["Cumulative_Earnings_Emp"] - merged["Cumulative_Earnings_Une"]

df = df.merge(merged[["Year","Gap"]], on="Year", how="left")
```

### Output file
`data/career_trajectories.csv`

Columns: Year, Track, Annual_Salary,
Cumulative_Earnings, Gap

### Methodology note to add as CSV comment row
"MODELLED PROJECTION: based on BLS OES median wages,
BLS Employment Cost Index raise rates and NY Fed
college labor market data. Not a guarantee of
individual outcomes."

### Print on completion
```
✅ Career trajectory model complete
   Year 5  gap: $[amount]
   Year 10 gap: $[amount]
   Year 20 gap: $[amount]
```

---

## Task DA3 — Major-Level Trajectory Model
### Purpose
Build the personalised trajectories for Panel 3
calculator — one trajectory pair per major.

### Input
`data/nyfed_college_labor.csv`

### Tasks
- For each major calculate:
  - Underemployment rate (from NY Fed)
  - Probability of starting underemployed
  - Expected starting salary if employed correctly
  - Expected starting salary if underemployed
  - 20-year cumulative loss estimate
- Apply the same compound model as DA2
  but with major-specific starting salaries

### Output file
`data/career_trajectories_by_major.csv`

Columns: Major, Field, Graduation_Year,
Starting_Salary_Employed,
Starting_Salary_Underemployed,
Cumulative_Loss_5yr,
Cumulative_Loss_10yr,
Cumulative_Loss_20yr,
Underemployment_Rate

### Print on completion
```
✅ Major trajectories complete
   Majors processed: [n]
   Highest loss major: [major] $[amount]
   Lowest loss major:  [major] $[amount]
```

---

## Task DA4 — Geographic Job Openings Analysis
### Purpose
Build the city-level bubble map data for Panel 4.

### Inputs
- `data/bls_jolts_sectors.csv`
- `data/usajobs_postings.csv`
- `data/census_population_by_metro.csv`

### Tasks
- Aggregate job openings by city
- Join with Census population data
- Calculate per capita openings:
  Per_Capita = (Total_Openings / Population) * 100000
- Calculate dominant industry per city
  (industry with highest % of openings)
- Calculate % breakdown by industry per city
- Add city latitude and longitude for map plotting
  Use a built-in lookup table of major US city coordinates

### Output file
`data/bls_metro_job_openings.csv`

Columns: City, State, Lat, Lon,
Total_Openings, Population,
Per_Capita_Openings, Dominant_Industry,
Tech_Pct, Finance_Pct, Health_Pct,
Education_Pct, Manufacturing_Pct,
Government_Pct, Media_Pct, Leisure_Pct

### Print on completion
```
✅ Geographic analysis complete
   Cities analysed: [n]
   Highest total openings: [city] [number]
   Highest per capita:     [city] [number]
```

---

## Task DA5 — Social Capital Index
### Purpose
Build the scatter plot data for Panel 5.
This is a composite index — not a single published formula.
Must be clearly labelled as such.

### Inputs
- `data/census_education_by_state.csv`
- `data/census_income_by_state.csv`
- `data/nyfed_college_labor.csv`
- `data/burning_glass_research.csv`

### Components and weights
Clearly comment each component and its source:

```python
# Component 1 — Internship access (30% weight)
# Source: NACE 2023, Internexxus 2024
# High income families = higher internship access

# Component 2 — First generation penalty (25% weight)
# Source: Science Publishing Group 2025
# First gen graduates earn 9.2-14.4% less

# Component 3 — Geographic opportunity (25% weight)
# Source: BLS LAUS metro employment data
# Metro area opportunity index

# Component 4 — Parental education network (20% weight)
# Source: Census Bureau educational attainment
# % of parents with college education

social_capital_index = (
    internship_score  * 0.30 +
    first_gen_score   * 0.25 +
    geo_score         * 0.25 +
    network_score     * 0.20
)
```

### Demographic groups to calculate
- First generation graduates by race/ethnicity
- Continuing generation graduates by race/ethnicity
- By income quartile (bottom 25%, middle 50%, top 25%)
- By metro vs rural location

### Output file
`data/social_capital_analysis.csv`

Columns: Demographic_Group, Social_Capital_Index,
Employment_Probability, Sample_Size,
Parental_Education_Pct, Internship_Access_Pct,
Metro_Opportunity_Score, Generation_Status

### Print on completion
```
✅ Social capital index complete
   Groups analysed: [n]
   Highest index: [group] [score]
   Lowest index:  [group] [score]
   Correlation with employment: [r value]
```

---

## Task DA6 — Interventions Analysis
### Purpose
Build the horizontal bar chart data for Panel 6.

### Input
`data/burning_glass_research.csv`

### Published intervention impact figures

| Intervention | Impact | Source |
|---|---|---|
| Paid internship | +85% | NACE 2023 |
| Geographic relocation | +67% | Burning Glass 2024 |
| Technical bootcamp | +52% | Burning Glass 2024 |
| Industry switch | +48% | Burning Glass 2024 |
| Graduate degree | +41% | BLS data |
| Professional certification | +38% | Burning Glass 2024 |
| Alumni networking | +31% | Burning Glass 2024 |
| Unpaid internship | +18% | NACE 2023 |

### Tasks
- Build clean DataFrame from above figures
- Sort by impact descending
- Add source and notes columns
- Add colour hex column matching industry palette

### Output file
`data/interventions_analysis.csv`

Columns: Intervention, Impact_Pct,
Source, Notes, Colour_Hex

### Print on completion
```
✅ Interventions analysis complete
   Interventions ranked: [n]
   Most effective: [intervention] +[%]
   Least effective: [intervention] +[%]
```

---

## Task DA7 — Run All (run_analyst.py)

Create a single script that runs all analyst
tasks in correct order:

```python
tasks = [
    "DA1 — State unemployment analysis",
    "DA2 — Career trajectory model",
    "DA3 — Major-level trajectories",
    "DA4 — Geographic job openings",
    "DA5 — Social capital index",
    "DA6 — Interventions analysis",
]
```

Run with:
```bash
python3 analysis/run_analyst.py
```

---

## Handoff to Data Visualiser Agent

When all analyst tasks complete the following
files must exist in `data/`:

- [ ] analysis_state_unemployment.csv
- [ ] career_trajectories.csv
- [ ] career_trajectories_by_major.csv
- [ ] bls_metro_job_openings.csv
- [ ] social_capital_analysis.csv
- [ ] interventions_analysis.csv

Print final checklist with row counts before
declaring analyst work complete.

All modelled files must include a
`Methodology_Note` column or header comment
clearly stating they are projections —
not raw observed data.