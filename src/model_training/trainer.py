import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

class ModelTrainer:

    def __init__(self, data_dir: Path, model_dir: Path):
        self.data_dir = data_dir
        self.model_dir = model_dir

    def train(self):
        X = pd.read_csv(self.data_dir / "features.csv")
        y = pd.read_csv(self.data_dir / "labels.csv")

        model = LogisticRegression(max_iter=200)
        model.fit(X, y.values.ravel())

        preds = model.predict(X)
        acc = accuracy_score(y, preds)

        self.model_dir.mkdir(parents=True, exist_ok=True)
        model_path = self.model_dir / "model.pkl"
        joblib.dump(model, model_path)
        return model_path


      
