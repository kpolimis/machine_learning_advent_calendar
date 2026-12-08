"""Tests for src/data/ingestion.py."""

from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from src.data.ingestion import (
    MAX_RETRIES,
    PAGE_SIZE,
    TAXI_SCHEMA,
    _get_page,
    fetch_chicago_taxi,
)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _make_session(responses: list) -> MagicMock:
    """Return a mock requests.Session whose get() yields *responses* in order."""
    session = MagicMock()
    session.get.side_effect = responses
    return session


def _ok_response(data: list[dict]) -> MagicMock:
    resp = MagicMock()
    resp.status_code = 200
    resp.json.return_value = data
    resp.raise_for_status.return_value = None
    return resp


def _error_response(status: int) -> MagicMock:
    import requests

    resp = MagicMock()
    resp.status_code = status
    resp.raise_for_status.side_effect = requests.HTTPError(f"status {status}")
    return resp


def _minimal_trip(trip_id: str = "t1") -> dict:
    return {
        "trip_id": trip_id,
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


# ---------------------------------------------------------------------------
# _get_page
# ---------------------------------------------------------------------------


class TestGetPage:
    def test_success_returns_data(self):
        rows = [_minimal_trip()]
        session = _make_session([_ok_response(rows)])
        result = _get_page(session, {"$limit": 1, "$offset": 0}, app_token="")
        assert result == rows

    def test_empty_page_returned(self):
        session = _make_session([_ok_response([])])
        result = _get_page(session, {}, app_token="")
        assert result == []

    def test_app_token_sent_in_header(self):
        session = _make_session([_ok_response([])])
        _get_page(session, {}, app_token="mytoken")
        _, kwargs = session.get.call_args
        assert kwargs.get("headers", {}).get("X-App-Token") == "mytoken"

    def test_basic_auth_when_credentials_given(self):
        session = _make_session([_ok_response([])])
        _get_page(session, {}, app_token="", key_id="kid", key_secret="ksec")
        _, kwargs = session.get.call_args
        assert kwargs.get("auth") == ("kid", "ksec")

    def test_no_auth_when_no_credentials(self):
        session = _make_session([_ok_response([])])
        _get_page(session, {}, app_token="")
        _, kwargs = session.get.call_args
        assert kwargs.get("auth") is None

    @patch("src.data.ingestion.time.sleep")
    def test_retries_on_429(self, mock_sleep):
        import requests as req_lib

        retryable = MagicMock()
        retryable.status_code = 429
        retryable.raise_for_status.side_effect = req_lib.HTTPError("retryable status 429")

        success = _ok_response([_minimal_trip()])
        session = _make_session([retryable, success])

        result = _get_page(session, {}, app_token="")
        assert len(result) == 1
        mock_sleep.assert_called_once()

    @patch("src.data.ingestion.time.sleep")
    def test_raises_after_max_retries(self, mock_sleep):
        import requests as req_lib

        bad = MagicMock()
        bad.status_code = 500
        bad.raise_for_status.side_effect = req_lib.HTTPError("retryable status 500")

        session = _make_session([bad] * MAX_RETRIES)
        with pytest.raises(RuntimeError, match="failed after"):
            _get_page(session, {}, app_token="")
        # sleep is called after every attempt (including the last)
        assert mock_sleep.call_count == MAX_RETRIES


# ---------------------------------------------------------------------------
# fetch_chicago_taxi
# ---------------------------------------------------------------------------


class TestFetchChicagoTaxi:
    def _build_session_mock(self, trip_rows: list[dict]) -> MagicMock:
        """Return a session that serves max-ts then all pages."""
        max_ts_resp = _ok_response([{"max_ts": "2024-01-17T00:00:00.000"}])
        page_resp = _ok_response(trip_rows)
        empty_resp = _ok_response([])
        session = MagicMock()
        session.get.side_effect = [max_ts_resp, page_resp, empty_resp]
        return session

    def test_invalid_weeks_raises(self, tmp_path):
        with pytest.raises(ValueError, match="weeks must be"):
            fetch_chicago_taxi(weeks=0, app_token="", output_dir=tmp_path)

    def test_no_rows_raises(self, tmp_path):
        max_ts_resp = _ok_response([{"max_ts": "2024-01-17T00:00:00.000"}])
        empty = _ok_response([])
        session_mock = MagicMock()
        session_mock.get.side_effect = [max_ts_resp, empty]
        with (
            patch("src.data.ingestion.requests.Session", return_value=session_mock),
            pytest.raises(RuntimeError, match="No rows returned"),
        ):
            fetch_chicago_taxi(weeks=1, app_token="", output_dir=tmp_path)

    def test_happy_path_writes_parquet(self, tmp_path):
        trips = [_minimal_trip(f"t{i}") for i in range(5)]
        session_mock = self._build_session_mock(trips)
        with patch("src.data.ingestion.requests.Session", return_value=session_mock):
            out = fetch_chicago_taxi(weeks=1, app_token="", output_dir=tmp_path)
        assert out.exists()
        assert out.suffix == ".parquet"
        df = pd.read_parquet(out)
        assert len(df) == 5

    def test_manifest_written_alongside_parquet(self, tmp_path):
        trips = [_minimal_trip(f"t{i}") for i in range(3)]
        session_mock = self._build_session_mock(trips)
        with patch("src.data.ingestion.requests.Session", return_value=session_mock):
            out = fetch_chicago_taxi(weeks=2, app_token="", output_dir=tmp_path)
        manifest_path = out.with_suffix(".sha256.json")
        assert manifest_path.exists()
        manifest = json.loads(manifest_path.read_text())
        assert manifest["rows"] == 3
        assert manifest["weeks_requested"] == 2
        assert len(manifest["sha256"]) == 64

    def test_filename_encodes_weeks_and_date(self, tmp_path):
        trips = [_minimal_trip()]
        session_mock = self._build_session_mock(trips)
        with patch("src.data.ingestion.requests.Session", return_value=session_mock):
            out = fetch_chicago_taxi(weeks=3, app_token="", output_dir=tmp_path)
        assert "3w" in out.name
        assert out.name.startswith("chicago_taxi_")

    def test_output_dir_created_if_missing(self, tmp_path):
        subdir = tmp_path / "new" / "nested"
        trips = [_minimal_trip()]
        session_mock = self._build_session_mock(trips)
        with patch("src.data.ingestion.requests.Session", return_value=session_mock):
            out = fetch_chicago_taxi(weeks=1, app_token="", output_dir=subdir)
        assert subdir.exists()
        assert out.exists()

    def test_paginates_multiple_pages(self, tmp_path):
        """When first page is full (PAGE_SIZE rows), a second page is fetched."""
        full_page = [_minimal_trip(f"t{i}") for i in range(PAGE_SIZE)]
        last_page = [_minimal_trip("t_last")]

        max_ts_resp = _ok_response([{"max_ts": "2024-01-17T00:00:00.000"}])
        session_mock = MagicMock()
        session_mock.get.side_effect = [
            max_ts_resp,
            _ok_response(full_page),
            _ok_response(last_page),
            _ok_response([]),  # safety stop
        ]

        with patch("src.data.ingestion.requests.Session", return_value=session_mock):
            out = fetch_chicago_taxi(weeks=1, app_token="", output_dir=tmp_path)

        df = pd.read_parquet(out)
        assert len(df) == PAGE_SIZE + 1


# ---------------------------------------------------------------------------
# Schema
# ---------------------------------------------------------------------------


class TestTaxiSchema:
    def test_valid_data_passes(self):
        df = pd.DataFrame([_minimal_trip()])
        validated = TAXI_SCHEMA.validate(df)
        assert len(validated) == 1

    def test_duplicate_trip_id_fails(self):
        import pandera.errors

        df = pd.DataFrame([_minimal_trip("dup"), _minimal_trip("dup")])
        with pytest.raises(pandera.errors.SchemaError):
            TAXI_SCHEMA.validate(df)

    def test_null_trip_id_fails(self):
        import pandera.errors

        row = _minimal_trip()
        row["trip_id"] = None
        df = pd.DataFrame([row])
        with pytest.raises(pandera.errors.SchemaError):
            TAXI_SCHEMA.validate(df)

    def test_negative_fare_fails(self):
        import pandera.errors

        row = _minimal_trip()
        row["fare"] = "-5"
        df = pd.DataFrame([row])
        with pytest.raises(pandera.errors.SchemaError):
            TAXI_SCHEMA.validate(df)

    def test_extra_columns_allowed(self):
        row = {**_minimal_trip(), "extra_col": "value"}
        df = pd.DataFrame([row])
        validated = TAXI_SCHEMA.validate(df)
        assert "extra_col" in validated.columns
