import json
import pandas as pd
from pathlib import Path

LOG_FILE = Path("logs/predictions.log")
STATS_FILE = Path("monitoring/stats.json")

def compute_stats():
    if not LOG_FILE.exists():
        print("No prediction logs found.")
        return

    records = []
    with open(LOG_FILE, "r") as f:
        for line in f:
            records.append(json.loads(line)["input"])

    df = pd.DataFrame(records)

    stats = {
        "mean": df.mean().to_dict(),
        "std": df.std().to_dict()
    }

    STATS_FILE.parent.mkdir(exist_ok=True)
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=2)

    print("Drift statistics updated ✔")

if __name__ == "__main__":
    compute_stats()
