# The Unlevel Playing Field
## Master Project Instructions for Claude Code

---

## Project Overview

A data dashboard investigating how a graduate's first
job determines the rest of their career. Built using
Python, Dash, Plotly and live government APIs.

This file is the master orchestration document.
Read it first. Then read the relevant agent file
before beginning any task.

---

## The Analytical Thesis

43% of US college graduates start their careers
underemployed. Those who do are five times more
likely to still be underemployed five years later.
Over 20 years the cumulative earnings loss can
exceed $889,000.

The dashboard makes this visible through six panels
of data — from national overview to personal
financial impact to root cause to solution.

---

## Tech Stack

- Python 3.x
- Dash + Plotly — dashboard and charts
- dash-bootstrap-components — layout grid
- pandas — data processing
- requests — API calls
- python-dotenv — environment variable security
- playwright — web scraping via MCP

Install all dependencies:
```bash
pip install dash plotly dash-bootstrap-components
pip install pandas requests python-dotenv
```

---

## Security — Non-Negotiable

All API keys and sensitive values live in .env only.
Never in code. Never committed to GitHub.

Required .env entries:
```
BLS_API_KEY=your_key_here
USAJOBS_API_KEY=your_key_here
USAJOBS_EMAIL=your_email_here
CENSUS_API_KEY=your_key_here
```

Required .gitignore entries:
```
.env
cache/
data/
__pycache__/
*.pyc
.DS_Store
```

If any API key is found in any committed file
stop everything and remove it immediately.

---

## Project Structure

```
job_market_dashboard/
├── .env                       <- NEVER commit
├── .gitignore
├── claude.md                  <- this file
├── requirements.txt
├── app.py                     <- main Dash entry point
├── agents/
│   ├── backend_dev.md
│   ├── data_analyst.md
│   ├── data_visualiser.md
│   ├── data_visualiser2.md
│   ├── frontend_dev.md
│   └── tester.md
├── backend/
│   ├── cache_manager.py
│   ├── fetch_bls.py
│   ├── fetch_usajobs.py
│   ├── fetch_census.py
│   ├── fetch_nyfed.py
│   ├── scrape_burning_glass.py
│   └── run_backend.py
├── analysis/
│   ├── analyse_states.py
│   ├── model_trajectories.py
│   ├── model_by_major.py
│   ├── analyse_geography.py
│   ├── build_social_capital.py
│   ├── analyse_interventions.py
│   └── run_analyst.py
├── components/
│   ├── header.py
│   ├── panel1_map.py
│   ├── panel2_trap.py
│   ├── panel3_calculator.py
│   ├── panel4_geography.py
│   ├── panel5_network.py
│   └── panel6_works.py
├── callbacks/
│   ├── callbacks_panel1.py
│   ├── callbacks_panel2.py
│   ├── callbacks_panel3.py
│   └── callbacks_panel4.py
├── assets/
│   └── style.css
├── cache/                     <- NEVER commit
└── data/                      <- NEVER commit
```

---

## Data Sources

| Source | Method | Key needed |
|---|---|---|
| BLS unemployment, wages, JOLTS | API | BLS_API_KEY |
| USAJobs federal job postings | API | USAJOBS_API_KEY + EMAIL |
| Census income and population | API | CENSUS_API_KEY |
| NY Fed college labor data | CSV download | None |
| Burning Glass research stats | Playwright scrape | None |

---

## Dashboard Panels

| Panel | Title | Chart type |
|---|---|---|
| 1 | The Entry Point | Choropleth map |
| 2 | The Trap | Animated dual line chart |
| 3 | The Money | Interactive calculator |
| 4 | The Geography | Bubble map |
| 5 | The Network Gap | Scatter plot |
| 6 | What Actually Works | Horizontal bar chart |

Full visual specifications in:
- agents/data_visualiser.md  Panels 1, 2, 3
- agents/data_visualiser2.md Panels 4, 5, 6

---

## Design Language

Japanese minimalist — generous white space,
restrained colour, typography as statement.

Primary colours:
- Deep plum:  #4C243B — main data colour
- Deep navy:  #1A2A4C — secondary data colour
- Muted gray: #888888 — subtitles and captions
- White:      #FFFFFF — all backgrounds always

Font: Noto Sans or Inter throughout.
One chart per panel. Nothing unnecessary.

---

## Agent Workflow — Correct Order

Work through agents strictly in this order.
Do not skip stages. Do not proceed past a stage
until the tester has verified it.

Step 1 — Backend Developer
Read: agents/backend_dev.md
Run:  python3 backend/run_backend.py
Test: Stage 1 tests in agents/tester.md

Step 2 — Data Analyst
Read: agents/data_analyst.md
Run:  python3 analysis/run_analyst.py
Test: Stage 2 tests in agents/tester.md

Step 3 — Data Visualiser
Read: agents/data_visualiser.md
Read: agents/data_visualiser2.md
Build all chart components
Test: Stage 3 tests in agents/tester.md

Step 4 — Frontend Developer
Read: agents/frontend_dev.md
Build: app.py and all components
Test: Stage 4 tests in agents/tester.md

Step 5 — Integration Test
Run:  python3 backend/run_backend.py
Run:  python3 analysis/run_analyst.py
Run:  python3 app.py
Test: Stage 5 tests in agents/tester.md

---

## Caching Rules

Every API call checks cache before fetching.
Cache lives in cache/ folder — never committed.

| Source | Cache duration |
|---|---|
| BLS | 24 hours |
| USAJobs | 6 hours |
| Census | 30 days |
| NY Fed | 7 days |
| Burning Glass | 7 days |

Cache manager: backend/cache_manager.py

---

## Methodological Transparency

Some outputs are modelled projections built from
published statistics — not raw observed data.
These must always be clearly labelled in both
code comments and the dashboard itself.

Modelled outputs — must include methodology note:
- Career trajectory projections (DA2, DA3)
- Social capital index (DA5)

The social capital index is a composite measure.
It is not a single published formula.
Theoretical basis: Bourdieu (1986)
The Forms of Capital.
This must be disclosed in the dashboard.

---

## Running the Dashboard

Step 1 — fetch all data
python3 backend/run_backend.py

Step 2 — run all analysis
python3 analysis/run_analyst.py

Step 3 — launch dashboard
python3 app.py

Opens at: http://127.0.0.1:8050

---

## GitHub — What to Commit

Commit:
- All Python files
- All markdown files
- requirements.txt
- assets/style.css
- README.md

Never commit:
- .env
- cache/ folder
- data/ folder
- Any file containing an API key

---

## README.md — Required Content

The project README must include:
- Project title and one sentence description
- Screenshot of the dashboard
- Data sources with links
- Installation instructions
- How to run
- Methodology note on modelled projections
- Author name and bootcamp

---

## Definition of Done

The project is complete when:

- All 6 panels render correctly
- All toggles and interactions work
- All 22 tester checks pass
- No API keys in any committed file
- Dashboard loads in under 5 seconds
- README.md complete with screenshot
- requirements.txt complete
- Pushed to GitHub