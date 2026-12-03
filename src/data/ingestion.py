"""Chicago taxi trip ingestion from the Socrata Open Data API.

Design decisions (see panel synthesis, Dec 2026):

- **Explicit paging** with ``$limit`` / ``$offset`` and ``$order=trip_id`` so
  pages are deterministic and the loop terminates on the first short page.
- **Retry with exponential backoff** — Socrata rate-limits anonymous and
  token-bearing clients alike; a manual loop keeps us dependency-light.
- **Pandera schema validation** on the assembled frame, so bad upstream data
  fails loudly at ingest time instead of silently corrupting Day 2+.
- **Honest filenames**: the output name encodes the *requested window*
  (``{weeks}w``) and the run date, never a row count we didn't verify.
- **Integrity manifest**: a sha256 manifest is written alongside the Parquet
  file so downstream notebooks can detect a stale or tampered dataset.

Usage::

    from pathlib import Path
    from src.data.ingestion import fetch_chicago_taxi

    path = fetch_chicago_taxi(
        weeks=2,
        app_token=os.getenv("SOCRATA_APP_TOKEN", ""),
        key_id=os.getenv("SOCRATA_API_KEY", ""),
        key_secret=os.getenv("SOCRATA_API_SECRET", ""),
        output_dir=Path("datasets/raw"),
    )
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import logging
import time
from pathlib import Path

import pandas as pd
import pandera as pa
import requests

logger = logging.getLogger(__name__)

DOMAIN = "data.cityofchicago.org"
DATASET_ID = "wrvz-psew"  # Taxi Trips (2013-2023)
BASE_URL = f"https://{DOMAIN}/resource/{DATASET_ID}.json"

PAGE_SIZE = 50_000  # Socrata caps JSON pages at 50k without pagination tricks
MAX_RETRIES = 5
BACKOFF_BASE_SECONDS = 2.0
REQUEST_TIMEOUT_SECONDS = 120

SELECT_COLUMNS = (
    "trip_id, taxi_id, trip_start_timestamp, trip_end_timestamp, "
    "trip_seconds, trip_miles, pickup_community_area, "
    "dropoff_community_area, fare, tips, tolls, extras, trip_total, "
    "payment_type, company"
)

#: Validation contract for the assembled dataset. ``coerce=True`` converts the
#: all-string Socrata JSON payload into real dtypes; checks are deliberately
#: loose (nullable, non-negative) because raw city data is messy by nature —
#: cleaning is Day 2's job, *detecting breakage* is ingestion's job.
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


def _get_page(
    session: requests.Session,
    params: dict[str, str | int],
    app_token: str,
    key_id: str = "",
    key_secret: str = "",
) -> list[dict]:
    """Fetch one page with exponential-backoff retry on 429/5xx/network errors."""
    headers = {"X-App-Token": app_token} if app_token else {}
    auth = (key_id, key_secret) if key_id and key_secret else None
    last_error: Exception | None = None
    for attempt in range(MAX_RETRIES):
        try:
            resp = session.get(
                BASE_URL, params=params, headers=headers, auth=auth, timeout=REQUEST_TIMEOUT_SECONDS
            )
            if resp.status_code in (429, 500, 502, 503, 504):
                raise requests.HTTPError(f"retryable status {resp.status_code}")
            resp.raise_for_status()
            return resp.json()
        except (requests.RequestException, ValueError) as exc:  # ValueError: bad JSON
            last_error = exc
            sleep_for = BACKOFF_BASE_SECONDS * (2**attempt)
            logger.warning(
                "Socrata request failed (attempt %d/%d): %s — retrying in %.1fs",
                attempt + 1,
                MAX_RETRIES,
                exc,
                sleep_for,
            )
            time.sleep(sleep_for)
    raise RuntimeError(f"Socrata request failed after {MAX_RETRIES} attempts") from last_error


def fetch_chicago_taxi(
    weeks: int,
    app_token: str,
    output_dir: Path,
    key_id: str = "",
    key_secret: str = "",
) -> Path:
    """Download the most recent *weeks* of Chicago taxi trips to Parquet.

    Pages through the Socrata API with explicit ``$limit``/``$offset`` ordered
    by ``trip_id`` (deterministic), validates the result against
    :data:`TAXI_SCHEMA`, writes a Parquet file with an honest name, and drops a
    ``.sha256.json`` manifest next to it.

    Args:
        weeks: Size of the trailing time window, in weeks.
        app_token: Socrata app token (``SOCRATA_APP_TOKEN``). Empty string
            allowed but hits stricter anonymous rate limits.
        output_dir: Directory for the Parquet file + manifest. Created if missing.
        key_id: Socrata API key ID (``SOCRATA_API_KEY``) for Basic Auth.
        key_secret: Socrata API key secret (``SOCRATA_API_SECRET``).

    Returns:
        Path to the written Parquet file:
        ``output_dir / "chicago_taxi_{weeks}w_{YYYYMMDD}.parquet"``.
    """
    if weeks < 1:
        raise ValueError(f"weeks must be >= 1, got {weeks}")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    session = requests.Session()

    # Anchor the window to the newest trip actually present in the dataset.
    newest = _get_page(
        session,
        {"$select": "max(trip_start_timestamp) as max_ts"},
        app_token,
        key_id=key_id,
        key_secret=key_secret,
    )
    max_ts = pd.Timestamp(newest[0]["max_ts"])
    window_start = (max_ts - pd.Timedelta(weeks=weeks)).isoformat()
    logger.info("Fetching trips from %s to %s (%d weeks)", window_start, max_ts, weeks)

    where = f"trip_start_timestamp >= '{window_start}'"
    frames: list[pd.DataFrame] = []
    offset = 0
    while True:
        page = _get_page(
            session,
            {
                "$select": SELECT_COLUMNS,
                "$where": where,
                "$order": "trip_id",  # stable ordering => reproducible pages
                "$limit": PAGE_SIZE,
                "$offset": offset,
            },
            app_token,
            key_id=key_id,
            key_secret=key_secret,
        )
        if page:
            frames.append(pd.DataFrame.from_records(page))
        logger.info("page at offset %d -> %d rows", offset, len(page))
        if len(page) < PAGE_SIZE:  # short page == final page
            break
        offset += PAGE_SIZE

    if not frames:
        raise RuntimeError(f"No rows returned for the last {weeks} week(s) window")

    df = pd.concat(frames, ignore_index=True)
    df = TAXI_SCHEMA.validate(df)

    run_date = dt.date.today().strftime("%Y%m%d")
    out_path = output_dir / f"chicago_taxi_{weeks}w_{run_date}.parquet"
    df.to_parquet(out_path, index=False)

    digest = hashlib.sha256(out_path.read_bytes()).hexdigest()
    manifest = {
        "file": out_path.name,
        "sha256": digest,
        "rows": int(len(df)),
        "columns": list(df.columns),
        "weeks_requested": weeks,
        "window_start": window_start,
        "window_end": max_ts.isoformat(),
        "dataset_id": DATASET_ID,
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }
    manifest_path = out_path.with_suffix(".sha256.json")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    logger.info("Wrote %s (%d rows) + manifest %s", out_path, len(df), manifest_path.name)
    return out_path
