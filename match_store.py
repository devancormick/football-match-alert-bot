import json
from pathlib import Path
from typing import List, Dict, Any

from config import MATCHES_FILE


def load_matches() -> List[Dict[str, Any]]:
    if not MATCHES_FILE.exists():
        return []
    with open(MATCHES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_matches(matches: List[Dict[str, Any]]) -> None:
    MATCHES_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(MATCHES_FILE, "w", encoding="utf-8") as f:
        json.dump(matches, f, indent=2, ensure_ascii=False)


def add_match(match: Dict[str, Any]) -> None:
    matches = load_matches()
    match_id = match.get("fixture_id") or match.get("id")
    if any(m.get("fixture_id") == match_id or m.get("id") == match_id for m in matches):
        return
    matches.append(match)
    save_matches(matches)


def add_matches_from_csv(csv_path: Path) -> int:
    import csv
    matches = load_matches()
    added = 0
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            fixture_id = row.get("fixture_id") or row.get("id")
            if not fixture_id:
                continue
            if any(m.get("fixture_id") == fixture_id or m.get("id") == fixture_id for m in matches):
                continue
            matches.append({
                "fixture_id": int(fixture_id) if str(fixture_id).isdigit() else fixture_id,
                "league": row.get("league", ""),
                "home": row.get("home", ""),
                "away": row.get("away", ""),
                "start_time": row.get("start_time", ""),
            })
            added += 1
    if added:
        save_matches(matches)
    return added
