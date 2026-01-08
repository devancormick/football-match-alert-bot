import sys
from pathlib import Path

from config import API_FOOTBALL_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, POLL_INTERVAL_SECONDS
from match_store import load_matches, add_matches_from_csv
from api_football import get_live_fixture, get_fixture_events, get_fixture_statistics, is_live, parse_score
from conditions import check_conditions
from telegram_notify import send_match_alert


def build_state(fixture_id: int) -> dict | None:
    fixture = get_live_fixture(fixture_id)
    if not fixture or not is_live(fixture.get("fixture", {}).get("status", {})):
        return None
    goals = (fixture.get("goals") or {})
    events = get_fixture_events(fixture_id)
    statistics = get_fixture_statistics(fixture_id)
    return {
        "goals": goals,
        "events": events,
        "statistics": statistics,
        "fixture": fixture,
    }


def default_rules():
    return [
        {"type": "total_goals", "value": 2},
        {"type": "red_card", "value": ""},
    ]


def poll_once(seen_triggered: set, rules: list | None = None):
    rules = rules or default_rules()
    matches = load_matches()
    for m in matches:
        fid = m.get("fixture_id") or m.get("id")
        if not fid:
            continue
        try:
            state = build_state(int(fid))
        except Exception:
            continue
        if not state:
            continue
        key = (fid,)
        triggered = check_conditions(state, rules)
        if not triggered:
            continue
        for r in triggered:
            rule_key = (fid, r.get("type"), str(r.get("value", "")))
            if rule_key in seen_triggered:
                continue
            send_match_alert(state["fixture"], state, [r])
            seen_triggered.add(rule_key)


def run_scheduler():
    from apscheduler.schedulers.blocking import BlockingScheduler
    seen = set()
    scheduler = BlockingScheduler()
    scheduler.add_job(lambda: poll_once(seen), "interval", seconds=POLL_INTERVAL_SECONDS)
    poll_once(seen)
    scheduler.start()


def main():
    if not API_FOOTBALL_KEY or not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Set API_FOOTBALL_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID in .env")
        sys.exit(1)

    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "upload" and len(sys.argv) > 2:
            path = Path(sys.argv[2])
            n = add_matches_from_csv(path)
            print(f"Added {n} matches from {path}")
            return
        if cmd == "once":
            poll_once(set())
            return
    run_scheduler()


if __name__ == "__main__":
    main()
