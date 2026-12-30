from __future__ import annotations

import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

from scripts.api.utils import load_or_create_model

app = FastAPI(title="ML Advent Calendar API")

model = load_or_create_model()


class PredictRequest(BaseModel):
    features: list[float]


class PredictResponse(BaseModel):
    prediction: int
    probabilities: list[float]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest) -> PredictResponse | dict[str, str]:
    """Run inference on a single feature vector."""
    x = np.array(req.features).reshape(1, -1)
    pred = model.predict(x)
    prob = model.predict_proba(x).tolist()[0]
    return PredictResponse(prediction=int(pred[0]), probabilities=prob)


@app.get("/sample")
def sample_data(n: int = 5) -> dict[str, list[list[float]]]:
    """Return a small synthetic dataset sample for testing."""
    rng = np.random.default_rng(0)
    X_sample = rng.normal(size=(n, 10))
    return {"data": X_sample.tolist()}
