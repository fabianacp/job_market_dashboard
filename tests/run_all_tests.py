import os
import sys
import glob
import time
import importlib
import subprocess
import requests as req
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

PASS = "PASS"
FAIL = "FAIL"
results = {}


def check(name, condition, detail=""):
    status = PASS if condition else FAIL
    # Store by short key (e.g. "T1.1") for summary counting
    short_key = name.split(" ")[0]
    results[short_key] = status
    icon = "✅" if condition else "❌"
    print(f"  {icon} {name}: {status}" + (f" ({detail})" if detail else ""))
    return condition


# ── Stage 1 — Backend ────────────────────────────────────────────────────────
print("\n" + "═" * 50)
print("STAGE 1 — BACKEND TESTS")
print("═" * 50)

required_backend = [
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

t11 = all(
    os.path.exists(f) and os.path.getsize(f) > 0 and len(pd.read_csv(f)) > 0
    for f in required_backend
)
check("T1.1 File existence", t11)

sensitive = [s for s in [
    os.getenv("BLS_API_KEY"), os.getenv("USAJOBS_API_KEY"), os.getenv("USAJOBS_EMAIL")
] if s]
t12 = True
for fp in glob.glob("**/*.py", recursive=True) + glob.glob("**/*.md", recursive=True):
    with open(fp, errors="ignore") as f:
        content = f.read()
    for secret in sensitive:
        if secret and secret in content:
            t12 = False
check("T1.2 No API key leaks", t12)

with open(".gitignore") as f:
    gi = f.read()
t13 = all(e in gi for e in [".env", "cache/", "data/", "__pycache__/"])
check("T1.3 .gitignore correct", t13)

df_st = pd.read_csv("data/bls_state_unemployment.csv")
t14 = df_st["State_Code"].nunique() == 50
check("T1.4 All 50 states", t14, f"{df_st['State_Code'].nunique()} states")

t15 = len(df_st[df_st["Unemployment_Rate"] < 0]) == 0
check("T1.5 No negative rates", t15)

# ── Stage 2 — Analyst ────────────────────────────────────────────────────────
print("\n" + "═" * 50)
print("STAGE 2 — DATA ANALYST TESTS")
print("═" * 50)

required_analyst = [
    "data/analysis_state_unemployment.csv",
    "data/career_trajectories.csv",
    "data/career_trajectories_by_major.csv",
    "data/bls_metro_job_openings.csv",
    "data/social_capital_analysis.csv",
    "data/interventions_analysis.csv",
]
t21 = all(os.path.exists(f) and len(pd.read_csv(f)) > 0 for f in required_analyst)
check("T2.1 All analysis files", t21)

df_traj = pd.read_csv("data/career_trajectories.csv")
yr0 = df_traj[df_traj["Year"] == 0]
gap0 = (yr0[yr0["Track"] == "Correctly_Employed"]["Annual_Salary"].values[0] -
        yr0[yr0["Track"] == "Underemployed"]["Annual_Salary"].values[0])
gaps = df_traj.dropna(subset=["Gap"]).groupby("Year")["Gap"].first()
grows = all(gaps[y] >= gaps[y - 1] for y in range(1, 20))
t22 = 9000 <= gap0 <= 11000 and grows
check("T2.2 Trajectory maths", t22, f"yr0 gap=${gap0:,.0f}")

df_sc = pd.read_csv("data/social_capital_analysis.csv")
t23 = (0 <= df_sc["Social_Capital_Index"].min() and
       df_sc["Social_Capital_Index"].max() <= 100 and
       0 <= df_sc["Employment_Probability"].min() and
       df_sc["Employment_Probability"].max() <= 100)
check("T2.3 Social capital range", t23)

df_int = pd.read_csv("data/interventions_analysis.csv")
impacts = df_int["Impact_Pct"].tolist()
t24 = impacts == sorted(impacts, reverse=True)
check("T2.4 Interventions sorted", t24)

df_geo = pd.read_csv("data/bls_metro_job_openings.csv")
t25 = len(df_geo[df_geo["Lat"].isna() | df_geo["Lon"].isna()]) == 0
check("T2.5 Cities have lat/lon", t25)

# ── Stage 3 — Visualisation ──────────────────────────────────────────────────
print("\n" + "═" * 50)
print("STAGE 3 — VISUALISATION TESTS")
print("═" * 50)

sys.path.insert(0, ".")
modules = [
    "components.panel1_map",
    "components.panel2_trap",
    "components.panel3_calculator",
    "components.panel4_geography",
    "components.panel5_network",
    "components.panel6_works",
]
t31 = True
for mod in modules:
    try:
        importlib.import_module(mod)
    except Exception as e:
        print(f"    ❌ {mod}: {e}")
        t31 = False
check("T3.1 All modules import", t31)

t32 = True
try:
    from components.panel1_map import make_choropleth, U3_COLORS
    from components.panel2_trap import make_trajectory_chart
    from components.panel4_geography import make_bubble_map
    from components.panel5_network import make_scatter
    from components.panel6_works import make_bar_chart
    make_choropleth("Unemployment_Rate", U3_COLORS)
    make_trajectory_chart()
    make_bubble_map()
    make_scatter()
    make_bar_chart()
except Exception as e:
    print(f"    ❌ Render error: {e}")
    t32 = False
check("T3.2 Figures render", t32)

from components.panel4_geography import INDUSTRY_COLORS
t33 = (INDUSTRY_COLORS.get("Technology") == "#4C243B" and
       INDUSTRY_COLORS.get("Finance") == "#1A2A4C" and
       INDUSTRY_COLORS.get("Leisure & Hospitality") == "#AAAAAA" and
       INDUSTRY_COLORS.get("Government") == "#2A3A4A")
check("T3.3 Industry colours", t33)

from components.panel1_map import U3_COLORS, U6_COLORS
t34 = U3_COLORS == ["#F5ECF0", "#4C243B"] and U6_COLORS == ["#ECF0F5", "#1A2A4C"]
check("T3.4 Choropleth gradients", t34)

# ── Stage 4 — Frontend ───────────────────────────────────────────────────────
print("\n" + "═" * 50)
print("STAGE 4 — FRONTEND TESTS")
print("═" * 50)

# Start app in background
proc = subprocess.Popen(
    [sys.executable, "app.py"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
time.sleep(4)

try:
    start = time.time()
    resp = req.get("http://127.0.0.1:8050", timeout=10)
    load_time = time.time() - start
    html_content = resp.text

    t41 = resp.status_code == 200
    check("T4.1 Dashboard loads", t41, f"status={resp.status_code}")

    t42 = load_time < 5
    check("T4.2 Load time <5s", t42, f"{load_time:.2f}s")

    # Dash renders IDs via React; check the layout JSON endpoint instead of raw HTML
    required_ids = [
        "choropleth-map", "counter-display",
        "btn-u3", "btn-u6",
        "major-dropdown", "year-slider",
        "bubble-map", "scatter-plot", "interventions-chart",
    ]
    try:
        layout_resp = req.get("http://127.0.0.1:8050/_dash-layout", timeout=10)
        layout_json = layout_resp.text
    except Exception:
        layout_json = html_content
    missing = [i for i in required_ids if i not in layout_json]
    t43 = len(missing) == 0
    check("T4.3 All element IDs present", t43,
          f"missing: {missing}" if missing else "all found")

    t44 = True
    for secret in sensitive:
        if secret and secret in html_content:
            t44 = False
    check("T4.4 No API keys in HTML", t44)

except Exception as e:
    print(f"  ❌ Could not reach dashboard: {e}")
    t41 = t42 = t43 = t44 = False
    check("T4.1 Dashboard loads", False)
    check("T4.2 Load time <5s", False)
    check("T4.3 All element IDs present", False)
    check("T4.4 No API keys in HTML", False)
finally:
    proc.terminate()

t45 = os.path.exists("requirements.txt")
if t45:
    with open("requirements.txt") as f:
        reqs = f.read()
    t45 = all(p in reqs for p in ["dash", "plotly", "pandas", "python-dotenv"])
check("T4.5 requirements.txt complete", t45)

# ── Final Summary ─────────────────────────────────────────────────────────────
print("\n" + "═" * 50)
print("THE UNLEVEL PLAYING FIELD — TEST REPORT")
print("═" * 50)

stage1 = sum(results.get(f"T1.{i}", FAIL) == PASS for i in range(1, 6))
stage2 = sum(results.get(f"T2.{i}", FAIL) == PASS for i in range(1, 6))
stage3 = sum(results.get(f"T3.{i}", FAIL) == PASS for i in range(1, 5))
stage4 = sum(results.get(f"T4.{i}", FAIL) == PASS for i in range(1, 6))
total  = stage1 + stage2 + stage3 + stage4

print(f"Stage 1 — Backend:       {stage1}/5 passed")
print(f"Stage 2 — Analyst:       {stage2}/5 passed")
print(f"Stage 3 — Visualisation: {stage3}/4 passed")
print(f"Stage 4 — Frontend:      {stage4}/5 passed")
print("─" * 50)
print(f"Total: {total}/19 passed")
status = "READY TO DEPLOY ✅" if total == 19 else "NEEDS FIXES ❌"
print(f"Status: {status}")
print("═" * 50)
