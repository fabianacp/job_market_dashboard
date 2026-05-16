import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("USAJOBS_API_KEY")
EMAIL   = os.getenv("USAJOBS_EMAIL")

url = "https://data.usajobs.gov/api/search"

headers = {
    "Host":          "data.usajobs.gov",
    "User-Agent":    EMAIL,
    "Authorization-Key": API_KEY
}

params = {
    "Keyword":        "data analyst",
    "LocationName":   "United States",
    "ResultsPerPage": "10"
}

response = requests.get(url, headers=headers, params=params)

if response.status_code == 200:
    data = response.json()
    jobs = data["SearchResult"]["SearchResultItems"]
    print(f"✅ USAJOBS CONNECTION SUCCESSFUL!")
    print(f"Total jobs found: {data['SearchResult']['SearchResultCount']}")
    print(f"\nFirst 5 jobs:")
    for job in jobs[:5]:
        j = job["MatchedObjectDescriptor"]
        print(f"  📋 {j['PositionTitle']}")
        print(f"     {j['OrganizationName']}")
        print(f"     {j['PositionLocationDisplay']}")
        print(f"     Salary: {j['PositionRemuneration'][0]['MinimumRange']} - {j['PositionRemuneration'][0]['MaximumRange']}")
        print()
else:
    print(f"❌ Error: {response.status_code}")
    print(response.text)