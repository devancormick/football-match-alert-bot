import asyncio
from typing import Dict, Any, List

from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID


def _get_bot() -> Bot:
    return Bot(token=TELEGRAM_BOT_TOKEN)


def format_match_alert(fixture: Dict[str, Any], state: Dict[str, Any], triggered_rules: List[Dict]) -> str:
    goals = state.get("goals", {})
    home_goals = goals.get("home", 0)
    away_goals = goals.get("away", 0)
    home_team = (fixture.get("teams") or {}).get("home", {}).get("name", "Home")
    away_team = (fixture.get("teams") or {}).get("away", {}).get("name", "Away")
    lines = [
        "Match alert",
        "",
        f"{home_team} {home_goals} - {away_goals} {away_team}",
        "",
        "Conditions met:",
    ]
    for r in triggered_rules:
        lines.append(f"  - {r.get('type', '')}: {r.get('value', '')}")
    return "\n".join(lines)


async def send_alert_async(message: str) -> bool:
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return False
    bot = _get_bot()
    await bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)
    return True


def send_alert(message: str) -> bool:
    return asyncio.run(send_alert_async(message))


def send_match_alert(fixture: Dict[str, Any], state: Dict[str, Any], triggered_rules: List[Dict]) -> bool:
    text = format_match_alert(fixture, state, triggered_rules)
    return send_alert(text)
