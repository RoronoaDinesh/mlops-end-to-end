import os
import pandas as pd
from pathlib import Path


def ingest_data(source_url: str, output_dir: str):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / "dataset.csv"

    print("Downloading data...")
    df = pd.read_csv(source_url)
    df.to_csv(file_path, index=False)
    print(f"Data saved to {file_path}")


if __name__ == "__main__":
    DATA_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
    OUTPUT_PATH = "data/raw"
    ingest_data(DATA_URL, OUTPUT_PATH)
