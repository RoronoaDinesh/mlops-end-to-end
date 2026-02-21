from pathlib import Path
from src.model_training.trainer import ModelTrainer
from src.model_evaluation.evaluator import ModelEvaluator
import shutil


def main():
    processed_data_path = Path("data/processed")
    model_dir = Path("models")

    trainer = ModelTrainer(
        data_dir=processed_data_path,
        model_dir=model_dir
    )

    new_model_path = trainer.train()

    evaluator = ModelEvaluator(
        test_data_path=Path("data/processed/test.pkl"),
        model_path=new_model_path,
        baseline_model_path=Path("models/baseline.pkl")
    )

    old_acc, new_acc = evaluator.evaluate()

    print(f"Old model accuracy: {old_acc}")
    print(f"New model accuracy: {new_acc}")

    if new_acc > old_acc:
        shutil.copy(new_model_path, "models/baseline.pkl")
        print("New model promoted to production ✔")
    else:
        print("New model rejected ❌")


if __name__ == "__main__":
    main()

