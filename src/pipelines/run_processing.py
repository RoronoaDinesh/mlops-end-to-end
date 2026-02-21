from pathlib import Path
from src.data_processing.processor import DataProcessor

def main():
    raw_path = Path("data/raw/dataset.csv")
    processed_path = Path("data/processed")

    processor = DataProcessor(
        raw_path=raw_path,
        processed_path=processed_path
    )

    processor.process()

if __name__ == "__main__":
    main()
