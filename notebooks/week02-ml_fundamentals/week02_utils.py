import logging
from pathlib import Path

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


def _make_synthetic(n: int = 50_000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    ts = pd.Timestamp("2026-01-05") + pd.to_timedelta(np.sort(rng.integers(0, 42 * 86400, n)), "s")
    days = (ts - ts[0]).days.to_numpy()
    hour = ts.hour
    dow = ts.day_of_week
    miles = rng.gamma(2.0, 1.8, n).round(2)
    secs = (miles * rng.normal(240, 40, n) + rng.normal(180, 60, n)).clip(60).round()
    fare = (3.25 + 2.25 * miles + 0.40 * secs / 60 + rng.normal(0, 1.5, n)).clip(3.25).round(2)
    card = rng.random(n) < 0.62
    rate = np.clip(
        0.12
        + 0.05 * days / 42
        + 0.03 * np.sin(days / 7 * 2 * np.pi)
        + 0.06 * (np.isin(hour, [7, 8, 17, 18]) & (dow < 5))
        + 0.04 * np.cos((hour - 19) / 24 * 2 * np.pi)
        - 0.015 * np.sqrt(fare),
        0,
        None,
    )
    return pd.DataFrame(
        {
            "trip_start_timestamp": ts,
            "trip_seconds": secs,
            "trip_miles": miles,
            "fare": fare,
            "tips": np.where(card, fare * rate * rng.lognormal(0, 0.35, n), 0).round(2),
            "payment_type": np.where(card, "Credit Card", "Cash"),
            "company": rng.choice(["Flash Cab", "Sun Taxi", "City Service", "Medallion"], n),
        }
    )


def load_taxi(n: int = 50_000, seed: int = 42) -> pd.DataFrame:
    """Return the Week-1 Chicago taxi parquet if present, otherwise a seeded synthetic stand-in.

    Both paths produce the same columns (trip_start_timestamp, trip_seconds, trip_miles,
    fare, tips, payment_type, company, hour, dayofweek), sorted by time, with NaNs in
    the target columns dropped.
    """
    here = Path(__file__).parent
    candidates = sorted((here / "../../../datasets").rglob("chicago_taxi_*.parquet"))
    if candidates:
        df = pd.concat(map(pd.read_parquet, candidates), ignore_index=True)
        df["trip_start_timestamp"] = pd.to_datetime(df["trip_start_timestamp"])
    else:
        df = _make_synthetic(n, seed)
    df["hour"] = df["trip_start_timestamp"].dt.hour
    df["dayofweek"] = df["trip_start_timestamp"].dt.day_of_week
    result = (
        df.dropna(subset=["tips", "fare", "trip_miles", "trip_seconds"])
        .sort_values("trip_start_timestamp")
        .head(n)
        .reset_index(drop=True)
    )
    if result.empty:
        logger.warning(
            "load_taxi() produced an empty DataFrame (source rows: %d) — "
            "the parquet download likely failed or every row had NaN targets",
            len(df),
        )
        raise RuntimeError(
            "load_taxi() returned an empty DataFrame — data download likely failed. "
            "Delete any zero-byte chicago_taxi_*.parquet files under datasets/ and re-run."
        )
    return result
