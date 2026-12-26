# fit-ledger

Personal GitHub-tracked workout and conditioning ledger built around 30–45 minute sessions covering strength, balance, power, agility, and incline walking.

## Structure
- `config/athlete.yaml` — Baseline profile, time budget, and readiness rules.
- `routines/` — Versioned session templates.
- `logs/` — Append-only daily check-ins (`YYYY-MM-DD.yaml`).
- `scripts/next_target.py` — Simple double-progression helper.
- `.github/workflows/validate-logs.yml` — CI check on logged sessions.
