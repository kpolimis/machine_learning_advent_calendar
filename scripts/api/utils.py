"""Utility functions for the ML Advent Calendar FastAPI service."""

from __future__ import annotations

import logging
import os
from pathlib import Path

import numpy as np
from joblib import dump, load
from sklearn.ensemble import RandomForestClassifier

logger = logging.getLogger(__name__)

MODEL_PATH = os.getenv("MODEL_PATH", "/app/models/model.joblib")


def load_or_create_model() -> RandomForestClassifier:
    """Load a trained model from disk if it exists; otherwise train a synthetic one.

    Checks MODEL_PATH (env var, default ``/app/models/model.joblib``). If the file
    is absent a 500-sample RandomForest is trained on synthetic data and persisted so
    subsequent calls are fast.

    Returns:
        A fitted ``RandomForestClassifier`` ready to call ``.predict()`` on.
    """
    model_file = Path(MODEL_PATH)
    if model_file.exists():
        model: RandomForestClassifier = load(model_file)
        logger.info("Loaded model from %s", MODEL_PATH)
    else:
        logger.info("No model found at %s — creating synthetic RandomForestClassifier", MODEL_PATH)
        rng = np.random.default_rng(42)
        X = rng.normal(size=(500, 10))
        y = (X[:, 0] > 0).astype(int)
        model = RandomForestClassifier(n_estimators=10)
        model.fit(X, y)
        model_file.parent.mkdir(parents=True, exist_ok=True)
        dump(model, model_file)
        logger.info("Synthetic model saved to %s", MODEL_PATH)
    return model
