# Setup: Private Football Match Alert Bot

## Prerequisites

- Python 3.9+
- API-Football API key (api-football.com or RapidAPI)
- Telegram Bot Token and your Chat ID

## 1. Clone and install

```bash
cd football-match-alert-bot
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Environment

Copy `.env.example` to `.env` and set:

- `API_FOOTBALL_KEY` – your API-Football key
- `API_FOOTBALL_HOST` – e.g. `v3.football.api-sports.io` (or RapidAPI host)
- `TELEGRAM_BOT_TOKEN` – from @BotFather
- `TELEGRAM_CHAT_ID` – your private chat ID (e.g. from @userinfobot)
- `POLL_INTERVAL_SECONDS` – optional, default 90

## 3. Add matches

CSV format (e.g. `matches.csv`):

```csv
fixture_id,league,home,away,start_time
123456,Premier League,Team A,Team B,2025-02-01 15:00
```

Then:

```bash
python main.py upload matches.csv
```

Or add matches manually by editing `data/matches.json` (ensure `data/` exists).

## 4. Run

One-off check:

```bash
python main.py once
```

Continuous monitoring (polls every `POLL_INTERVAL_SECONDS`):

```bash
python main.py
```

## 5. Deploy (simple cloud)

- **Railway / Render:** Add this repo, set env vars, run `python main.py`.
- **VPS:** `pip install -r requirements.txt`, set `.env`, run with systemd or `nohup python main.py &`.

## Condition rules (default)

- Total goals ≥ 2
- Red card shown

Rules are defined in `main.py` (`default_rules()`). You can extend `conditions.py` and pass custom rules into the poll logic.
