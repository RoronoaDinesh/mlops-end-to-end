from pathlib import Path
from src.data_validation.validation import DataValidator

validator = DataValidator(
    data_path=Path("data/raw/dataset.csv"),
    schema_path=Path("config/schema.yaml")
)

validator.run_validation()
