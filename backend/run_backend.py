import sys
import os
import subprocess

TASKS = [
    ("BLS API",              "backend/fetch_bls.py"),
    ("USAJobs API",          "backend/fetch_usajobs.py"),
    ("Census API",           "backend/fetch_census.py"),
    ("NY Fed download",      "backend/fetch_nyfed.py"),
    ("Burning Glass scrape", "backend/scrape_burning_glass.py"),
]

REQUIRED_FILES = [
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


def main():
    # Run each fetch script
    for name, script in TASKS:
        print(f"\n{'=' * 50}")
        print(f"Running: {name}")
        print(f"{'=' * 50}")
        result = subprocess.run(
            [sys.executable, script],
            capture_output=False,
        )
        if result.returncode != 0:
            print(f"❌ {name} failed — check error above")
        else:
            print(f"✅ {name} complete")

    # Final checklist
    print(f"\n{'=' * 50}")
    print("BACKEND CHECKLIST")
    print(f"{'=' * 50}")
    import pandas as pd
    all_pass = True
    for f in REQUIRED_FILES:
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
        print("🎉 Backend data fetch complete!")
        print("All CSV files saved to data/ folder")
        print("Ready for Data Analyst agent")
    else:
        print("❌ Some files are missing — review errors above")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()
