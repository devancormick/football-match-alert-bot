# Private Football Match Alert Bot

Small private automation: monitor football matches via API-Football and get Telegram alerts when chosen in-play conditions are met.

## Features

- Upload match data via CSV or simple form (JSON)
- Real-time monitoring with API-Football
- Configurable in-play conditions (e.g. total goals, red card)
- Telegram notifications when conditions are met
- Background scheduler; suitable for a single instance (VPS or PaaS)

## Quick start

1. Install: `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and set API key, Telegram token, and chat ID
3. Add matches: `python main.py upload matches.csv`
4. Run: `python main.py` (or `python main.py once` for a single check)

See [docs/SETUP.md](docs/SETUP.md) for full setup and deployment.

## Project status

Private project, not a public app or SaaS.

---

**License:** Private. All rights reserved. Not for redistribution or commercial use.
