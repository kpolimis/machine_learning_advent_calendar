import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def extract_socrata_data_dict(url: str, dataset_id: str):
    """
    Fetches metadata from a Socrata dataset_id and returns a dataframe with:
    - column_name
    - field_name
    - description
    - format
    """
    
    # Socrata metadata endpoint
    socrata_url = f"{url}/api/views/{dataset_id}.json"
    
    # Fetch metadata
    metadata = requests.get(socrata_url).json()

    # Access resource section
    columns = metadata.get("columns", [])
    
    # Extract column-level metadata
    column_name = [c.get("name") for c in columns]
    field_name = [c.get("fieldName") for c in columns]
    description = [c.get("description", "") for c in columns]
    datatype =  [c.get("dataTypeName") for c in columns]

    # Convert to dataframe
    df = pd.DataFrame({
        "column_name": column_name,
        "field_name": field_name,
        "description": description,
        "datatype": datatype
    })
    # Drop rows where description is empty or missing
    df = df[df["description"].str.strip() != ""].reset_index(drop=True)
    
    return df


def get_percentiles_for_numeric(df):
    """
    Returns a dictionary where each numeric column maps to
    its 1st and 99th percentile values.
    
    Example:
    {
        'fare': {'p1': 0.0, 'p99': 52.4},
        'trip_miles': {'p1': 0.1, 'p99': 18.9}
    }
    """
    percentiles = {}
    numeric_cols = df.select_dtypes(include='number').columns
    
    for col in numeric_cols:
        p1 = df[col].quantile(0.01)
        p99 = df[col].quantile(0.99)
        percentiles[col] = {"p1": p1, "p99": p99}
    
    return percentiles


def get_percentile_bounds(df, column):
    """
    Returns the 1st and 99th percentile of a numeric column.
    
    Parameters:
        df (pd.DataFrame): input dataframe
        column (str): column name
        
    Returns:
        tuple: (p1, p99)
    """
    p1 = df[column].quantile(0.01)
    p99 = df[column].quantile(0.99)
    return p1, p99


def trim_outliers_all_numeric(df, cols=None):
    """
    Removes rows outside the 1st–99th percentile range
    for the specified numeric columns.

    Parameters:
        df (pd.DataFrame): input dataframe
        cols (list or None): list of numeric column names to trim.
                             If None, all numeric columns are used.
    """
    # If no columns given, use all numeric columns
    if cols is None:
        cols = df.select_dtypes(include='number').columns
    else:
        # Validate supplied columns are numeric
        cols = [c for c in cols if pd.api.types.is_numeric_dtype(df[c])]
        if len(cols) == 0:
            print("No valid numeric columns provided.")
            return df

    trimmed_df = df.copy()

    for col in cols:
        p1 = trimmed_df[col].quantile(0.01)
        p99 = trimmed_df[col].quantile(0.99)
        trimmed_df = trimmed_df[trimmed_df[col].between(p1, p99)]

    return trimmed_df


def plot_numeric_histograms(df, bins=50, figsize=(15, 12)):
    """
    Creates histograms for all numeric columns in the dataframe.

    Parameters:
        df (pd.DataFrame): input dataframe
        bins (int): number of histogram bins
        figsize (tuple): figure size
    """
    numeric_cols = df.select_dtypes(include='number').columns
    n = len(numeric_cols)

    # Create subplots — adjust rows/cols automatically
    rows = (n // 3) + (1 if n % 3 else 0)
    fig, axes = plt.subplots(rows, 3, figsize=figsize)
    axes = axes.flatten()  # Flatten to 1D index

    for i, col in enumerate(numeric_cols):
        sns.histplot(df[col], bins=bins, ax=axes[i])
        axes[i].set_title(col)

    # Hide unused axes (if any)
    for j in range(i + 1, len(axes)):
        axes[j].set_visible(False)

    plt.tight_layout()
    plt.show()
