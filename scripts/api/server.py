from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from utils import load_or_create_model
import os

app = FastAPI(title="ML Advent Calendar API")

# Load the model on startup
model = load_or_create_model()

class PredictRequest(BaseModel):
    features: list

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(req: PredictRequest):
    try:
        x = np.array(req.features).reshape(1, -1)
        pred = model.predict(x)
        prob = model.predict_proba(x).tolist()[0]
        return {"prediction": int(pred[0]), "probabilities": prob}
    except Exception as e:
        return {"error": str(e)}

@app.get("/sample")
def sample_data(n: int = 5):
    """Return a small synthetic dataset sample for testing."""
    rng = np.random.default_rng(0)
    X_sample = rng.normal(size=(n, 10))
    return {"data": X_sample.tolist()}
