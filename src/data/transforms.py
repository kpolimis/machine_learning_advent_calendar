"""Schema coercion and cleaning transforms for Chicago taxi trip data.

Separates the *what* (dtype coercion, range clipping) from the *how*
(HTTP paging, file I/O) in src/data/ingestion.py.

Design decisions
----------------
- ``TAXI_SCHEMA`` is defined here and re-exported from ``ingestion.py`` so
  existing imports keep working.
- ``coerce_taxi_dtypes`` applies the schema's coercions **without**
  re-validating — it is cheap and usable inside a streaming pipeline.
- ``clean_taxi_trips`` is Day 2's job: clip outliers, drop bad rows,
  add derived columns.  Ingestion should never call it; notebooks do.
"""

from __future__ import annotations

import pandas as pd
import pandera.pandas as pa

#: Validation contract for the assembled dataset.  ``coerce=True`` converts the
#: all-string Socrata JSON payload to real dtypes; checks are deliberately
#: loose (nullable, non-negative) because raw city data is messy by nature —
#: cleaning is Day 2's job, detecting breakage is ingestion's job.
TAXI_SCHEMA = pa.DataFrameSchema(
    {
        "trip_id": pa.Column(str, nullable=False, unique=True),
        "taxi_id": pa.Column(str, nullable=True),
        "trip_start_timestamp": pa.Column(pa.DateTime, nullable=False, coerce=True),
        "trip_end_timestamp": pa.Column(pa.DateTime, nullable=True, coerce=True),
        "trip_seconds": pa.Column(float, pa.Check.ge(0), nullable=True, coerce=True),
        "trip_miles": pa.Column(float, pa.Check.ge(0), nullable=True, coerce=True),
        "fare": pa.Column(float, pa.Check.ge(0), nullable=True, coerce=True),
        "tips": pa.Column(float, pa.Check.ge(0), nullable=True, coerce=True),
        "trip_total": pa.Column(float, pa.Check.ge(0), nullable=True, coerce=True),
        "payment_type": pa.Column(str, nullable=True),
        "company": pa.Column(str, nullable=True),
    },
    strict=False,  # allow extra columns (community areas, tolls, extras)
)

#: Numeric columns that have a natural floor of zero.
_NON_NEGATIVE_COLS = ["trip_seconds", "trip_miles", "fare", "tips", "trip_total"]

#: Columns that should be parsed as timestamps if they arrive as strings.
_TIMESTAMP_COLS = ["trip_start_timestamp", "trip_end_timestamp"]


def coerce_taxi_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """Coerce raw Socrata string columns to their target dtypes.

    This is a lightweight, schema-free version of ``TAXI_SCHEMA.validate()``.
    Use it inside streaming pipelines where you want dtype coercion without
    full Pandera validation overhead.

    Args:
        df: Raw DataFrame as returned by ``pd.DataFrame.from_records(page)``.

    Returns:
        A copy of *df* with timestamps parsed and numeric cols cast to float.
    """
    result = df.copy()
    for col in _TIMESTAMP_COLS:
        if col in result.columns:
            result[col] = pd.to_datetime(result[col], errors="coerce")
    for col in _NON_NEGATIVE_COLS:
        if col in result.columns:
            result[col] = pd.to_numeric(result[col], errors="coerce").astype("float64")
    return result


def clean_taxi_trips(
    df: pd.DataFrame,
    *,
    min_seconds: float = 60.0,
    max_seconds: float = 7200.0,
    min_miles: float = 0.1,
    max_miles: float = 100.0,
    max_fare: float = 500.0,
) -> pd.DataFrame:
    """Remove implausible rows and add derived columns.

    This is Day 2's cleaning step — it must NOT be called from ingestion code.
    Ingestion's job is to detect breakage; cleaning's job is to produce
    an analysis-ready frame.

    Rows removed:
    - ``trip_seconds`` outside ``[min_seconds, max_seconds]``
    - ``trip_miles`` outside ``[min_miles, max_miles]``
    - ``fare`` > ``max_fare``
    - ``trip_start_timestamp`` is null
    - ``trip_id`` is null or duplicated

    Columns added:
    - ``trip_duration_minutes``: ``trip_seconds / 60``
    - ``speed_mph``: ``trip_miles / (trip_seconds / 3600)``, NaN when seconds == 0
    - ``tip_rate``: ``tips / fare``, NaN when fare == 0

    Args:
        df: Coerced DataFrame (output of ``coerce_taxi_dtypes`` or ingestion).
        min_seconds: Minimum trip duration in seconds.
        max_seconds: Maximum trip duration in seconds.
        min_miles: Minimum trip distance in miles.
        max_miles: Maximum trip distance in miles.
        max_fare: Maximum fare in dollars.

    Returns:
        Cleaned DataFrame with derived columns appended.
    """
    out = df.copy()

    # Drop null / duplicate trip_id
    out = out.dropna(subset=["trip_id", "trip_start_timestamp"])
    out = out.drop_duplicates(subset=["trip_id"])

    # Filter implausible numeric ranges
    if "trip_seconds" in out.columns:
        out = out[out["trip_seconds"].between(min_seconds, max_seconds)]
    if "trip_miles" in out.columns:
        out = out[out["trip_miles"].between(min_miles, max_miles)]
    if "fare" in out.columns:
        out = out[out["fare"] <= max_fare]

    # Derived columns
    if "trip_seconds" in out.columns:
        out["trip_duration_minutes"] = out["trip_seconds"] / 60.0
        out["speed_mph"] = out["trip_miles"] / (out["trip_seconds"] / 3600.0).replace(
            0, float("nan")
        )
    if "tips" in out.columns and "fare" in out.columns:
        out["tip_rate"] = out["tips"] / out["fare"].replace(0, float("nan"))

    return out.reset_index(drop=True)
