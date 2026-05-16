import requests
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("BLS_API_KEY")

url = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

# ── Series IDs ────────────────────────────────────────────────────────────────
series_names = {
    # Unemployment indicators
    "LNS14000000": "Official_Unemployment_U3",
    "LNS13327709": "Real_Underemployment_U6",
    "LNS11300000": "Labor_Force_Participation",
    # JOLTS job openings
    "JTSJOL":      "Job_Openings_Total_Nonfarm",
    "JTS1000JOL":  "Job_Openings_Private",
    "JTS9000JOL":  "Job_Openings_Government",
    "JTS2300JOL":  "Job_Openings_Construction",
    "JTS7200JOL":  "Job_Openings_Accommodation_Food",
}

payload = {
    "seriesid":        list(series_names.keys()),
    "startyear":       "2020",
    "endyear":         "2026",
    "registrationkey": API_KEY
}

response = requests.post(url, json=payload)
data = response.json()

rows = []
for series in data["Results"]["series"]:
    sid  = series["seriesID"]
    name = series_names[sid]
    for item in series["data"]:
        rows.append({
            "Year":      item["year"],
            "Month":     item["periodName"],
            "Period":    item["period"],
            "Indicator": name,
            "Value":     float(item["value"]) if item["value"] != "-" else None
        })

df = pd.DataFrame(rows)
df = df.sort_values(["Indicator", "Year", "Period"]).reset_index(drop=True)

print(f"✅ BLS DATA FETCHED!")
print(f"Shape: {df.shape}")
print(f"\nIndicators:")
for ind in sorted(df["Indicator"].unique()):
    print(f"   📊 {ind}")

df.to_csv("data/bls_all_indicators.csv", index=False)
print(f"\n✅ Saved to data/bls_all_indicators.csv")