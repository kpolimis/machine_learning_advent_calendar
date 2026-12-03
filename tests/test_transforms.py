"""Tests for src/data/transforms.py."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src.data.transforms import (
    TAXI_SCHEMA,
    clean_taxi_trips,
    coerce_taxi_dtypes,
)


def _raw_trip(**overrides) -> dict:
    base = {
        "trip_id": "t1",
        "taxi_id": "taxi_abc",
        "trip_start_timestamp": "2024-01-10T08:00:00.000",
        "trip_end_timestamp": "2024-01-10T08:30:00.000",
        "trip_seconds": "1800",
        "trip_miles": "5.2",
        "fare": "12.50",
        "tips": "2.00",
        "trip_total": "14.50",
        "payment_type": "Credit Card",
        "company": "Yellow Cab",
    }
    return {**base, **overrides}


class TestCoerceTaxiDtypes:
    def test_timestamps_parsed(self):
        df = pd.DataFrame([_raw_trip()])
        result = coerce_taxi_dtypes(df)
        assert pd.api.types.is_datetime64_any_dtype(result["trip_start_timestamp"])

    def test_numeric_cols_cast_to_float(self):
        df = pd.DataFrame([_raw_trip()])
        result = coerce_taxi_dtypes(df)
        for col in ["trip_seconds", "trip_miles", "fare", "tips", "trip_total"]:
            assert pd.api.types.is_float_dtype(result[col]), col

    def test_missing_cols_are_skipped(self):
        df = pd.DataFrame([{"trip_id": "t1", "fare": "5.00"}])
        result = coerce_taxi_dtypes(df)
        assert result["fare"].dtype == float
        assert "trip_seconds" not in result.columns

    def test_bad_timestamp_coerces_to_nat(self):
        df = pd.DataFrame([_raw_trip(trip_start_timestamp="not-a-date")])
        result = coerce_taxi_dtypes(df)
        assert pd.isna(result["trip_start_timestamp"].iloc[0])

    def test_bad_numeric_coerces_to_nan(self):
        df = pd.DataFrame([_raw_trip(fare="INVALID")])
        result = coerce_taxi_dtypes(df)
        assert np.isnan(result["fare"].iloc[0])

    def test_does_not_mutate_input(self):
        df = pd.DataFrame([_raw_trip()])
        original_dtype = df["fare"].dtype
        coerce_taxi_dtypes(df)
        assert df["fare"].dtype == original_dtype


class TestCleanTaxiTrips:
    def _coerced(self, **overrides) -> pd.DataFrame:
        return coerce_taxi_dtypes(pd.DataFrame([_raw_trip(**overrides)]))

    def test_valid_row_passes_through(self):
        df = self._coerced()
        result = clean_taxi_trips(df)
        assert len(result) == 1

    def test_adds_derived_columns(self):
        df = self._coerced()
        result = clean_taxi_trips(df)
        assert "trip_duration_minutes" in result.columns
        assert "speed_mph" in result.columns
        assert "tip_rate" in result.columns

    def test_duration_minutes_correct(self):
        df = self._coerced(trip_seconds="3600")
        result = clean_taxi_trips(df)
        assert result["trip_duration_minutes"].iloc[0] == pytest.approx(60.0)

    def test_tip_rate_correct(self):
        df = self._coerced(fare="10.00", tips="2.00")
        result = clean_taxi_trips(df)
        assert result["tip_rate"].iloc[0] == pytest.approx(0.2)

    def test_zero_fare_tip_rate_is_nan(self):
        df = self._coerced(fare="0.00", tips="1.00")
        result = clean_taxi_trips(df)
        assert np.isnan(result["tip_rate"].iloc[0])

    def test_too_short_trip_removed(self):
        df = self._coerced(trip_seconds="30")  # below default min_seconds=60
        result = clean_taxi_trips(df)
        assert len(result) == 0

    def test_too_long_trip_removed(self):
        df = self._coerced(trip_seconds="99999")  # above max_seconds=7200
        result = clean_taxi_trips(df)
        assert len(result) == 0

    def test_excessive_fare_removed(self):
        df = self._coerced(fare="9999.00")  # above max_fare=500
        result = clean_taxi_trips(df)
        assert len(result) == 0

    def test_null_trip_id_removed(self):
        df = self._coerced()
        df.loc[0, "trip_id"] = None
        result = clean_taxi_trips(df)
        assert len(result) == 0

    def test_duplicate_trip_id_deduplicated(self):
        rows = [_raw_trip(), _raw_trip()]  # same trip_id = "t1"
        df = coerce_taxi_dtypes(pd.DataFrame(rows))
        result = clean_taxi_trips(df)
        assert len(result) == 1

    def test_custom_thresholds_respected(self):
        df = self._coerced(trip_seconds="120")  # 2 minutes
        result_strict = clean_taxi_trips(df, min_seconds=180)
        result_loose = clean_taxi_trips(df, min_seconds=60)
        assert len(result_strict) == 0
        assert len(result_loose) == 1

    def test_index_reset(self):
        rows = [_raw_trip(trip_id="t1"), _raw_trip(trip_id="t2")]
        df = coerce_taxi_dtypes(pd.DataFrame(rows))
        result = clean_taxi_trips(df)
        assert list(result.index) == list(range(len(result)))


class TestTaxiSchemaExport:
    def test_schema_importable_from_transforms(self):
        assert TAXI_SCHEMA is not None

    def test_schema_importable_from_ingestion(self):
        from src.data.ingestion import TAXI_SCHEMA as schema_from_ingestion

        assert schema_from_ingestion is TAXI_SCHEMA
