import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("BLS_API_KEY")

url = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

payload = {
    "seriesid": [
        "LNS14000000",  # Official unemployment rate (U-3)
        "LNS13327709",  # Underemployment rate (U-6)
        "LNS11300000",  # Labor force participation rate
    ],
    "startyear": "2020",
    "endyear": "2026",
    "registrationkey": API_KEY
}

series_names = {
    "LNS14000000": "Official Unemployment (U-3)",
    "LNS13327709": "Real Underemployment (U-6)",
    "LNS11300000": "Labor Force Participation"
}

response = requests.post(url, json=payload)
data = response.json()

if data["status"] == "REQUEST_SUCCEEDED":
    print("✅ BLS CONNECTION SUCCESSFUL!\n")
    for series in data["Results"]["series"]:
        sid = series["seriesID"]
        print(f"📊 {series_names[sid]}")
        for item in series["data"][:3]:
            print(f"   {item['year']} {item['periodName']}: {item['value']}%")
        print()
else:
    print("❌ Something went wrong")
    print(data)