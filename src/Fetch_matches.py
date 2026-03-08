import requests
from src.config import API_KEY, BASE_URL

def fetch_pl_matches(season=2025, status="FINISHED"):
    url = f"{BASE_URL}/competitions/PL/matches?season={season}&status={status}"

    headers = {
        "X-Auth-Token": API_KEY
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    return response.json()["matches"]