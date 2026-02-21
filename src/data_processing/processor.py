import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path
import joblib

class DataProcessor:
    def __init__(self, raw_path: Path, processed_path: Path):
        self.raw_path = raw_path
        self.processed_path = processed_path

    def process(self):
        df = pd.read_csv(self.raw_path)

        X = df.drop("species", axis=1)
        y = df["species"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        self.processed_path.mkdir(parents=True, exist_ok=True)

        X_train.to_csv(self.processed_path / "features.csv", index=False)
        y_train.to_csv(self.processed_path / "labels.csv", index=False)

        joblib.dump((X_test, y_test), self.processed_path / "test.pkl")

        print("Processing complete ✔")
