from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import json
from datetime import datetime
from pathlib import Path

app = FastAPI()

# Load production model
model = joblib.load("models/baseline.pkl")

# ----- Request schema -----
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


@app.get("/")
def home():
    return {"status": "Model is running"}


@app.post("/predict")
def predict(input_data: IrisInput):
    # Convert input to DataFrame
    df = pd.DataFrame([input_data.dict()])

    # Make prediction
    prediction = model.predict(df)[0]

    # ----- Logging -----
    log_entry = {
        "time": datetime.utcnow().isoformat(),
        "input": input_data.dict(),
        "prediction": prediction
    }

    Path("logs").mkdir(exist_ok=True)
    with open("logs/predictions.log", "a") as f:
        f.write(json.dumps(log_entry) + "\n")

    return {"prediction": prediction}

