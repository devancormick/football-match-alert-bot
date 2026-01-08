from typing import Dict, Any, Callable, List

ConditionRule = Dict[str, Any]
MatchState = Dict[str, Any]


def total_goals_at_least(threshold: int) -> Callable[[MatchState], bool]:
    def check(state: MatchState) -> bool:
        goals = state.get("goals", {})
        home = int(goals.get("home") or 0)
        away = int(goals.get("away") or 0)
        return (home + away) >= threshold
    return check


def home_goals_at_least(threshold: int) -> Callable[[MatchState], bool]:
    def check(state: MatchState) -> bool:
        goals = state.get("goals", {})
        home = int(goals.get("home") or 0)
        return home >= threshold
    return check


def away_goals_at_least(threshold: int) -> Callable[[MatchState], bool]:
    def check(state: MatchState) -> bool:
        goals = state.get("goals", {})
        away = int(goals.get("away") or 0)
        return away >= threshold
    return check


def red_card_any(state: MatchState) -> bool:
    events = state.get("events", [])
    return any(
        (e.get("detail") or "").lower() == "red card"
        for e in events
    )


def corners_total_at_least(statistics: List[Dict], threshold: int) -> Callable[[MatchState], bool]:
    def check(state: MatchState) -> bool:
        stats = state.get("statistics", statistics)
        total = 0
        for team_stat in stats:
            for s in team_stat.get("statistics", []):
                if (s.get("type") or "").lower() == "total corners":
                    total += int(s.get("value") or 0)
        return total >= threshold
    return check


BUILTIN_CONDITIONS = {
    "total_goals": total_goals_at_least,
    "home_goals": home_goals_at_least,
    "away_goals": away_goals_at_least,
    "red_card": lambda: (lambda s: red_card_any(s)),
}


def build_condition(rule: ConditionRule) -> Callable[[MatchState], bool]:
    kind = rule.get("type", "")
    if kind == "total_goals":
        return total_goals_at_least(int(rule.get("value", 0)))
    if kind == "home_goals":
        return home_goals_at_least(int(rule.get("value", 0)))
    if kind == "away_goals":
        return away_goals_at_least(int(rule.get("value", 0)))
    if kind == "red_card":
        return lambda s: red_card_any(s)
    return lambda _: False


def check_conditions(state: MatchState, rules: List[ConditionRule]) -> List[ConditionRule]:
    triggered = []
    for rule in rules:
        cond = build_condition(rule)
        if cond(state):
            triggered.append(rule)
    return triggered
