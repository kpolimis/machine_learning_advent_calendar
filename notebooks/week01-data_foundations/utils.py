from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
import requests
import seaborn as sns


def extract_socrata_data_dict(url: str, dataset_id: str) -> pd.DataFrame:
    """Fetch column-level metadata from a Socrata dataset and return it as a DataFrame.

    Columns returned: column_name, field_name, description, datatype.
    Rows with an empty description are dropped (they carry no useful schema info).

    Args:
        url: Base URL of the Socrata domain, e.g. ``"https://data.cityofchicago.org"``.
        dataset_id: Four-by-four identifier, e.g. ``"wrvz-psew"``.

    Returns:
        DataFrame with one row per documented column.
    """
    socrata_url = f"{url}/api/views/{dataset_id}.json"
    metadata = requests.get(socrata_url, timeout=30).json()
    columns = metadata.get("columns", [])

    df = pd.DataFrame(
        {
            "column_name": [c.get("name") for c in columns],
            "field_name": [c.get("fieldName") for c in columns],
            "description": [c.get("description", "") for c in columns],
            "datatype": [c.get("dataTypeName") for c in columns],
        }
    )
    return df[df["description"].str.strip() != ""].reset_index(drop=True)


def get_percentiles_for_numeric(df: pd.DataFrame) -> dict[str, dict[str, float]]:
    """Return p1 and p99 for every numeric column in *df*.

    Example::

        {
            'fare':       {'p1': 0.0, 'p99': 52.4},
            'trip_miles': {'p1': 0.1, 'p99': 18.9},
        }

    Args:
        df: Input DataFrame.

    Returns:
        Mapping of column name → ``{"p1": float, "p99": float}``.
    """
    percentiles: dict[str, dict[str, float]] = {}
    for col in df.select_dtypes(include="number").columns:
        percentiles[col] = {
            "p1": float(df[col].quantile(0.01)),
            "p99": float(df[col].quantile(0.99)),
        }
    return percentiles


def get_percentile_bounds(df: pd.DataFrame, column: str) -> tuple[float, float]:
    """Return the 1st and 99th percentile of a numeric column.

    Args:
        df: Input DataFrame.
        column: Name of a numeric column in *df*.

    Returns:
        ``(p1, p99)`` as floats.
    """
    return float(df[column].quantile(0.01)), float(df[column].quantile(0.99))


def trim_outliers_all_numeric(
    df: pd.DataFrame,
    cols: list[str] | None = None,
) -> pd.DataFrame:
    """Remove rows outside the 1st–99th percentile range for numeric columns.

    Args:
        df: Input DataFrame.
        cols: Numeric columns to trim. Defaults to all numeric columns.
            Non-numeric column names are silently skipped.

    Returns:
        A copy of *df* with out-of-range rows removed.
    """
    if cols is None:
        trimmed_cols = list(df.select_dtypes(include="number").columns)
    else:
        trimmed_cols = [c for c in cols if pd.api.types.is_numeric_dtype(df[c])]

    trimmed_df = df.copy()
    for col in trimmed_cols:
        p1 = trimmed_df[col].quantile(0.01)
        p99 = trimmed_df[col].quantile(0.99)
        trimmed_df = trimmed_df[trimmed_df[col].between(p1, p99)]

    return trimmed_df


def plot_numeric_histograms(
    df: pd.DataFrame,
    bins: int = 50,
    figsize: tuple[int, int] = (15, 12),
) -> None:
    """Plot histograms for all numeric columns in a DataFrame.

    Args:
        df: Input DataFrame.
        bins: Number of histogram bins.
        figsize: Matplotlib figure size ``(width, height)``.
    """
    numeric_cols = df.select_dtypes(include="number").columns
    n = len(numeric_cols)
    rows = (n // 3) + (1 if n % 3 else 0)
    fig, axes = plt.subplots(rows, 3, figsize=figsize)
    axes = axes.flatten()

    for i, col in enumerate(numeric_cols):
        sns.histplot(df[col], bins=bins, ax=axes[i])
        axes[i].set_title(col)

    for j in range(i + 1, len(axes)):
        axes[j].set_visible(False)

    plt.tight_layout()
    plt.show()
