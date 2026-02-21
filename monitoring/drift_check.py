import json
from pathlib import Path

TRAIN_STATS = Path("monitoring/training_stats.json")
LIVE_STATS = Path("monitoring/stats.json")

THRESHOLD = 2.0  # z-score threshold

def detect_drift():
    train = json.load(open(TRAIN_STATS))
    live = json.load(open(LIVE_STATS))

    drifted_features = []

    for feature in train["mean"]:
        train_mean = train["mean"][feature]
        train_std = train["std"][feature]
        live_mean = live["mean"][feature]

        if train_std == 0:
            continue

        z_score = abs(live_mean - train_mean) / train_std

        if z_score > THRESHOLD:
            drifted_features.append((feature, z_score))

    if drifted_features:
        print("⚠ Drift detected:")
        for f, z in drifted_features:
            print(f" - {f}: z-score = {z:.2f}")
        return True
    else:
        print("No significant drift detected ✔")
        return False

if __name__ == "__main__":
    detect_drift()
