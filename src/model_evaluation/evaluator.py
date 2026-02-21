import joblib
from pathlib import Path
from sklearn.metrics import accuracy_score

class ModelEvaluator:
    def __init__(self, test_data_path, model_path, baseline_model_path):
        self.test_data_path = test_data_path
        self.model_path = model_path
        self.baseline_model_path = baseline_model_path

    def evaluate(self):
        X_test, y_test = joblib.load(self.test_data_path)

        new_model = joblib.load(self.model_path)

        if self.baseline_model_path.exists():
            old_model = joblib.load(self.baseline_model_path)
            old_acc = accuracy_score(y_test, old_model.predict(X_test))
        else:
            old_acc = 0

        new_acc = accuracy_score(y_test, new_model.predict(X_test))

        return old_acc, new_acc
