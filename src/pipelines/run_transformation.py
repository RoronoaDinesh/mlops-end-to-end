from pathlib import Path
from src.data_transformation.transformer import DataTransformer

transformer = DataTransformer(
    input_path=Path("data/raw/dataset.csv"),
    output_dir=Path("data/processed")
)

transformer.transform()
