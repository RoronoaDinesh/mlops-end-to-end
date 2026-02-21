import subprocess
from monitoring.drift_check import detect_drift

def auto_retrain():
    drift = detect_drift()

    if drift:
        print("🚀 Triggering retraining pipeline...")
        subprocess.run(
            ["python", "src/pipelines/run_trainer.py"],
            check=True
        )
        print("✅ Retraining completed")
    else:
        print("🟢 Model is stable. No retraining needed.")

if __name__ == "__main__":
    auto_retrain()
