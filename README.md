# The Unlevel Playing Field

A data dashboard investigating how a graduate's first job determines the rest of their career — built with a mixed Python/JavaScript stack using Dash, Plotly, React, and Vite, powered by live government APIs.

---

## The Case

43% of US college graduates start their careers underemployed. Those who do are **five times more likely** to still be underemployed five years later. Over 20 years, the cumulative earnings loss can exceed **$889,000**.

This dashboard makes that visible — from national overview to personal financial impact to root cause to solution.

---

## Screenshots

**Panel 1 — The Entry Point**
The gap between official unemployment and the real underemployment rate, mapped by state.

![Panel 1 — Unemployment Map](jjob_market_1.png)
![Panel 1b — Underemployment View](job_market_1b.png)

**Panel 2 — The Trap**
Key statistics and a 20-year earnings divergence chart showing the compounding cost of a bad first job.

![Panel 2 — The Trap](job_market_2.png)

**Panel 3 — The Money**
An interactive calculator: select your major and graduation year to see your estimated lifetime earnings loss.

![Panel 3 — The Calculator](job_market_3.png)

**Panel 4 — The Geography**
A bubble map showing where college-level jobs are actually being created, by industry and volume.

![Panel 4 — Job Geography](job_market_4.png)
![Panel 4b — Per Capita View](job_market_4b.png)

**Panel 5 — The Invisible Variable**
Social capital — who you know — plotted against probability of starting in a college-level role.

![Panel 5 — Social Capital](job_market_5.png)

**Panel 6 — What Actually Works**
Evidence-ranked interventions and the industries with genuine entry-level opportunity right now.

![Panel 6 — What Works](job_market_6.png)
![Panel 6b — Where the Doors Are Open](job_market_7.png)

**Panel 7 — Priority Context**
AI Spending vs Federal Childcare — a React/Vite component comparing where national investment is actually going.

![Panel 7 — AI vs Childcare](job_market_8.png)
![Panel 7b — 2026 AI Capex](job_market_9.png)

---

## Data Sources

| Source | Data | Link |
|---|---|---|
| Bureau of Labor Statistics | Unemployment, wages, job openings (JOLTS) | [bls.gov/developers](https://www.bls.gov/developers/) |
| USAJobs | Federal job postings | [developer.usajobs.gov](https://developer.usajobs.gov/) |
| US Census Bureau | Income and population by state | [census.gov/data/developers](https://www.census.gov/data/developers.html) |
| NY Fed | College labor market outcomes | [newyorkfed.org](https://www.newyorkfed.org/research/college-labor-market) |
| Burning Glass Institute | Graduate employment research | [burningglassinstitute.org](https://www.burningglassinstitute.org/) |
| NACE | Internship and employment outcome data | [naceweb.org](https://www.naceweb.org/) |
| BLS Occupational Outlook Handbook | Industry growth and salary projections | [bls.gov/ooh](https://www.bls.gov/ooh/) |

---

## Tech Stack

This is a mixed Python/JavaScript project.

**Python backend and main dashboard**
- **Dash + Plotly** — dashboard framework and charts
- **dash-bootstrap-components** — responsive layout grid
- **pandas / numpy** — data processing
- **requests** — API calls
- **python-dotenv** — environment variable security
- **playwright** — web scraping

**React/Vite frontend (priorities chart panel)**
- **React 18** — component rendering
- **Vite** — build tooling and dev server
- **react-plotly.js** — Plotly charts within React
- **@vitejs/plugin-react** — fast refresh and JSX transform

---

## Installation

**Python dependencies**

```bash
git clone https://github.com/fabianacp/job_market_dashboard.git
cd job_market_dashboard
pip install -r requirements.txt
```

**JavaScript dependencies (React/Vite panel)**

```bash
cd frontend
npm install
npm run build
cd ..
```

**API keys required.** Create a `.env` file in the project root:

```
BLS_API_KEY=your_key_here
USAJOBS_API_KEY=your_key_here
USAJOBS_EMAIL=your_email_here
CENSUS_API_KEY=your_key_here
```

- BLS API key: [bls.gov/developers/home.htm](https://www.bls.gov/developers/home.htm)
- USAJobs API key: [developer.usajobs.gov](https://developer.usajobs.gov/APIRequest/Index)
- Census API key: [api.census.gov/data/key_signup.html](https://api.census.gov/data/key_signup.html)

---

## How to Run

```bash
# Step 1 — fetch all data
python3 backend/run_backend.py

# Step 2 — run all analysis
python3 analysis/run_analyst.py

# Step 3 — launch dashboard
python3 app.py
```

Opens at: **http://127.0.0.1:8050**

To develop the React panel in isolation:

```bash
cd frontend
npm run dev
```

---

## Project Structure

```
job_market_dashboard/
├── app.py                      ← main Dash entry point
├── backend/                    ← data fetching and caching
│   ├── fetch_bls.py
│   ├── fetch_usajobs.py
│   ├── fetch_census.py
│   ├── fetch_nyfed.py
│   └── run_backend.py
├── analysis/                   ← modelling and analysis scripts
│   └── run_analyst.py
├── components/                 ← one Dash component per panel
├── callbacks/                  ← Dash interactivity logic
├── frontend/                   ← React + Vite priorities chart
│   ├── src/
│   │   ├── components/PrioritiesChart/
│   │   └── App.jsx
│   ├── vite.config.js
│   └── package.json
├── assets/style.css            ← design system
└── agents/                     ← development agent briefs
```

---

## Methodology Note

Some outputs in this dashboard are **modelled projections** built from published statistics — not raw observed data.

**Career trajectory projections (Panels 2 and 3)**
Built from BLS Occupational Employment Statistics median wages and BLS Employment Cost Index raise rates. The $10,000 starting salary gap and 5× persistence multiplier are published findings from the Federal Reserve Bank of New York (2024) and Burning Glass Institute research. Individual outcomes vary. This models the statistical average for each major — not a guarantee.

**Social capital index (Panel 5)**
A composite measure constructed from published research on parental education, internship access, and professional network size. It is not a single published formula. Theoretical basis: Bourdieu (1986), *The Forms of Capital*. This index represents a modelled estimate, not a directly observed variable.

Where modelled outputs appear in the dashboard, they are clearly labelled as projections.

---

## Author

Fabian · Le Wagon Data Science Bootcamp
