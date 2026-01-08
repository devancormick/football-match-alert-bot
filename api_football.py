import requests
from typing import Dict, Any, Optional

from config import API_FOOTBALL_KEY, API_FOOTBALL_HOST


def get_live_fixture(fixture_id: int) -> Optional[Dict[str, Any]]:
    url = f"https://{API_FOOTBALL_HOST}/fixtures"
    params = {"id": fixture_id}
    headers = {"x-rapidapi-key": API_FOOTBALL_KEY, "x-rapidapi-host": API_FOOTBALL_HOST}
    resp = requests.get(url, params=params, headers=headers, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    if data.get("response"):
        return data["response"][0]
    return None


def get_fixture_events(fixture_id: int) -> list:
    url = f"https://{API_FOOTBALL_HOST}/fixtures/events"
    params = {"fixture": fixture_id}
    headers = {"x-rapidapi-key": API_FOOTBALL_KEY, "x-rapidapi-host": API_FOOTBALL_HOST}
    resp = requests.get(url, params=params, headers=headers, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return data.get("response", [])


def get_fixture_statistics(fixture_id: int) -> list:
    url = f"https://{API_FOOTBALL_HOST}/fixtures/statistics"
    params = {"fixture": fixture_id}
    headers = {"x-rapidapi-key": API_FOOTBALL_KEY, "x-rapidapi-host": API_FOOTBALL_HOST}
    resp = requests.get(url, params=params, headers=headers, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return data.get("response", [])


def parse_score(goals: Dict[str, Any]) -> tuple:
    home = int(goals.get("home") or 0)
    away = int(goals.get("away") or 0)
    return home, away


def is_live(status: Dict[str, Any]) -> bool:
    short = (status or {}).get("short", "")
    return short in ("1H", "2H", "HT", "ET", "P")
