"""Tests for notebooks/week02-ml_fundamentals/week02_utils.py (issue #25)."""

import sys
from pathlib import Path

import pandas as pd
import pytest

WEEK02_DIR = Path(__file__).parent.parent / "notebooks" / "week02-ml_fundamentals"
sys.path.insert(0, str(WEEK02_DIR))

import week02_utils  # noqa: E402


@pytest.fixture
def no_parquet(monkeypatch, tmp_path):
    """Point load_taxi() at an empty datasets dir so it never touches real downloads."""

    def fake_rglob(self, pattern):
        return iter([])

    monkeypatch.setattr(week02_utils.Path, "rglob", fake_rglob)
    return tmp_path


def test_load_taxi_synthetic_fallback(no_parquet):
    df = week02_utils.load_taxi(n=1_000)
    assert len(df) == 1_000
    expected = {
        "trip_start_timestamp",
        "trip_seconds",
        "trip_miles",
        "fare",
        "tips",
        "hour",
        "dayofweek",
    }
    assert expected.issubset(df.columns)
    assert not df[["tips", "fare", "trip_miles", "trip_seconds"]].isna().any().any()


def test_load_taxi_is_deterministic(no_parquet):
    a = week02_utils.load_taxi(n=500, seed=7)
    b = week02_utils.load_taxi(n=500, seed=7)
    pd.testing.assert_frame_equal(a, b)


def test_load_taxi_raises_on_empty(no_parquet, monkeypatch, caplog):
    real_synthetic = week02_utils._make_synthetic

    def empty_synthetic(n=50_000, seed=42):
        df = real_synthetic(16, seed)
        df["tips"] = float("nan")
        return df

    monkeypatch.setattr(week02_utils, "_make_synthetic", empty_synthetic)
    with caplog.at_level("WARNING"), pytest.raises(RuntimeError, match="empty DataFrame"):
        week02_utils.load_taxi()
    assert any("empty DataFrame" in r.message for r in caplog.records)
