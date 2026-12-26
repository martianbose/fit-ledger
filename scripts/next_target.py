from pathlib import Path
import yaml


def recommend_reps(entry: dict, reps_max: int = 12) -> str:
    reps = entry.get("reps", [])
    load = entry.get("load_kg", 0)
    if reps and all(r >= reps_max for r in reps):
        return f"{entry['exercise']}: increase load from {load} kg (hold clean form)"
    return f"{entry['exercise']}: keep {load} kg and push toward {reps_max} reps/set"


def main() -> None:
    logs = sorted(Path("logs").glob("*.yaml"))
    if not logs:
        print("No logs found.")
        return
    latest = logs[-1]
    data = yaml.safe_load(latest.read_text(encoding="utf-8"))
    print(f"Latest log: {latest.name} (RPE {data.get('session_rpe')})")
    for item in data.get("entries", []):
        print("-", recommend_reps(item))


if __name__ == "__main__":
    main()
