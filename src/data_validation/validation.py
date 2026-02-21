import pandas as pd
import yaml
from pathlib import Path

class DataValidator:

    def __init__(self, data_path: Path, schema_path: Path):
        self.data_path = data_path
        self.schema_path = schema_path

    def load_schema(self):
        with open(self.schema_path, "r") as f:
            return yaml.safe_load(f)

    def validate_columns(self, df, schema):
        expected_cols = schema["columns"].keys()
        if set(df.columns) != set(expected_cols):
            raise ValueError("Schema mismatch: columns do not match")

    def validate_dtypes(self, df, schema):
        for col, dtype in schema["columns"].items():
            if dtype == "float" and not pd.api.types.is_float_dtype(df[col]):
                raise TypeError(f"{col} is not float")
            if dtype == "object" and not pd.api.types.is_object_dtype(df[col]):
                raise TypeError(f"{col} is not object")

    def run_validation(self):
        df = pd.read_csv(self.data_path)
        schema = self.load_schema()
        self.validate_columns(df, schema)
        self.validate_dtypes(df, schema)
        print("Data validation passed ✔")
