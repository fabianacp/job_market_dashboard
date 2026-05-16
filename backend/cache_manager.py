import os
import json
import time

CACHE_DIR = "cache"


def get_cache(key, max_age_hours=24):
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, f"{key}.json")

    if not os.path.exists(path):
        return None

    age_seconds = time.time() - os.path.getmtime(path)
    if age_seconds > max_age_hours * 3600:
        print(f"Cache expired for {key} — fetching fresh data")
        return None

    print(f"✅ Using cached data for {key}")
    with open(path) as f:
        return json.load(f)


def set_cache(key, data):
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, f"{key}.json")
    with open(path, "w") as f:
        json.dump(data, f)
    print(f"💾 Cached: {key}")
