import pandas as pd
import json
from pathlib import Path

TRAIN_FEATURES = Path("data/processed/features.csv")
OUT_FILE = Path("monitoring/training_stats.json")

def compute_training_stats():
    df = pd.read_csv(TRAIN_FEATURES)

    stats = {
        "mean": df.mean().to_dict(),
        "std": df.std().to_dict()
    }

    with open(OUT_FILE, "w") as f:
        json.dump(stats, f, indent=2)

    print("Training statistics saved ✔")

if __name__ == "__main__":
    compute_training_stats()
