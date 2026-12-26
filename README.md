# fit-ledger

Personal GitHub-tracked workout and conditioning ledger built around 30–45 minute sessions covering strength, balance, power, agility, and incline walking.

## Structure
- `config/athlete.yaml` — Baseline profile, time budget, and readiness rules.
- `routines/` — Versioned session templates.
- `logs/` — Append-only daily check-ins (`YYYY-MM-DD.yaml`).
- `scripts/next_target.py` — Simple double-progression helper.
- `.github/workflows/validate-logs.yml` — CI check on logged sessions.

## Architecture

```mermaid
flowchart LR
    subgraph Repo["fit-ledger (GitHub Repo)"]
        CFG["config/athlete.yaml"]
        RTN["routines/*.yaml"]
        LOG["logs/YYYY-MM-DD.yaml"]
        SCR["scripts/next_target.py"]
        CI[".github/workflows/validate-logs.yml"]
    end

    USER(["User / zsh + gh CLI"]) -->|commits| LOG
    RTN --> SCR
    CFG --> SCR
    LOG --> SCR
    SCR -->|next target| USER
    LOG -->|push / PR| CI
    RTN -->|push / PR| CI
    CI --> GH(["GitHub Actions"])
```
