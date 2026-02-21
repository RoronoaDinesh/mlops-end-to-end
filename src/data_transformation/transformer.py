import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler

class DataTransformer:

    def __init__(self, input_path: Path, output_dir: Path):
        self.input_path = input_path
        self.output_dir = output_dir

    def transform(self):
        df = pd.read_csv(self.input_path)

        X = df.drop("species", axis=1)
        y = df["species"]

        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        output_dir = self.output_dir
        output_dir.mkdir(parents=True, exist_ok=True)

        pd.DataFrame(X_scaled, columns=X.columns).to_csv(
            output_dir / "features.csv", index=False
        )
        y.to_csv(output_dir / "labels.csv", index=False)

        print("Data transformation completed ✔")
