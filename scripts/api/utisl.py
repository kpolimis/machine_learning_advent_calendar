import os
from pathlib import Path

import numpy as np
from joblib import dump, load
from sklearn.ensemble import RandomForestClassifier

MODEL_PATH = os.getenv("MODEL_PATH", "/app/models/model.joblib")


def load_or_create_model():
    """Load a trained model if exists, else create a synthetic one."""
    model_file = Path(MODEL_PATH)
    if model_file.exists():
        model = load(model_file)
        print(f"Loaded model from {MODEL_PATH}")
    else:
        print("No model found, creating synthetic RandomForestClassifier...")
        rng = np.random.default_rng(42)
        X = rng.normal(size=(500, 10))
        y = (X[:, 0] > 0).astype(int)
        model = RandomForestClassifier(n_estimators=10)
        model.fit(X, y)
        model_file.parent.mkdir(parents=True, exist_ok=True)
        dump(model, model_file)
        print(f"Synthetic model trained and saved to {MODEL_PATH}")
    return model
