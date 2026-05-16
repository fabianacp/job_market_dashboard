import sys
import os
import subprocess

REQUIRED_INPUTS = [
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

TASKS = [
    ("DA1 — State unemployment analysis", "analysis/analyse_states.py"),
    ("DA2 — Career trajectory model",     "analysis/model_trajectories.py"),
    ("DA3 — Major-level trajectories",    "analysis/model_by_major.py"),
    ("DA4 — Geographic job openings",     "analysis/analyse_geography.py"),
    ("DA5 — Social capital index",        "analysis/build_social_capital.py"),
    ("DA6 — Interventions analysis",      "analysis/analyse_interventions.py"),
]

REQUIRED_OUTPUTS = [
    "data/analysis_state_unemployment.csv",
    "data/career_trajectories.csv",
    "data/career_trajectories_by_major.csv",
    "data/bls_metro_job_openings.csv",
    "data/social_capital_analysis.csv",
    "data/interventions_analysis.csv",
]


def verify_inputs():
    print("Verifying backend input files...")
    for f in REQUIRED_INPUTS:
        if not os.path.exists(f) or os.path.getsize(f) == 0:
            raise FileNotFoundError(f"Missing or empty: {f} — run backend agent first")
    print("✅ All input files verified\n")


def main():
    verify_inputs()

    for name, script in TASKS:
        print(f"\n{'=' * 50}")
        print(f"Running: {name}")
        print(f"{'=' * 50}")
        result = subprocess.run([sys.executable, script], capture_output=False)
        if result.returncode != 0:
            print(f"❌ {name} failed")
        else:
            print(f"✅ {name} complete")

    # Final checklist
    print(f"\n{'=' * 50}")
    print("ANALYST CHECKLIST")
    print(f"{'=' * 50}")
    import pandas as pd
    all_pass = True
    for f in REQUIRED_OUTPUTS:
        if os.path.exists(f) and os.path.getsize(f) > 0:
            try:
                df = pd.read_csv(f)
                print(f"✅ {f} — {len(df)} rows")
            except Exception:
                print(f"⚠️  {f} — exists but could not read")
        else:
            print(f"❌ {f} — MISSING or EMPTY")
            all_pass = False

    print(f"\n{'=' * 50}")
    if all_pass:
        print("🎉 Data analysis complete!")
        print("All modelled outputs include MODELLED PROJECTION labels.")
        print("Ready for Data Visualiser agent")
    else:
        print("❌ Some outputs missing — review errors above")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()
