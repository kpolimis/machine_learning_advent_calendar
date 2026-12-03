#!/usr/bin/env python3
"""
Generate Week 1 Day 1 Jupyter notebook for ML Engineer Advent Calendar
Data Ingestion, Profiling, and ETL Foundations
"""

from pathlib import Path

import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

nb = new_notebook()

# ---------- Cells ----------
cells = []

# 1. Intro
cells.append(
    new_markdown_cell(
        "# Week 1 - Day 1: Data Ingestion and Profiling\n\n"
        "Welcome to the first day of the ML Engineer Advent Calendar. "
        "Today we focus on ingesting raw data, profiling it, and creating the foundation for ETL pipelines. "
        "This notebook demonstrates best practices used in production ML workflows, including reproducible steps, logging, and feature preparation."
    )
)

# 2. Learning Goals
cells.append(
    new_markdown_cell(
        "## Learning Goals\n\n"
        "By the end of this notebook you will be able to:\n"
        "1. Load raw CSV/Parquet data locally.\n"
        "2. Inspect schema and descriptive statistics.\n"
        "3. Identify missing values and anomalies.\n"
        "4. Create reproducible ETL pipelines.\n"
        "5. Engineer initial ML features (trip duration, speed, temporal components)."
    )
)

# 3. Imports and logging setup
cells.append(
    new_code_cell(
        "import pandas as pd\nimport numpy as np\nfrom pathlib import Path\n"
        "import matplotlib.pyplot as plt\nimport seaborn as sns\nimport logging\n\n"
        "# Setup logging\nlogging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')"
    )
)

# 4. Load Dataset
cells.append(
    new_markdown_cell(
        "## 1. Load the dataset\nWe'll use a sampled version of the Chicago Taxi Trips dataset."
    )
)

cells.append(
    new_code_cell(
        "# Create local dataset folder\n"
        "data_dir = Path('../../datasets/week1_chicago_taxi')\n"
        "data_dir.mkdir(parents=True, exist_ok=True)\n\n"
        "# Generate synthetic sample\n"
        "n = 1000\nrng = np.random.default_rng(42)\n"
        "df = pd.DataFrame({\n"
        "    'trip_start_timestamp': pd.to_datetime('2022-01-01') + pd.to_timedelta(rng.integers(0, 86400*30, size=n), unit='s'),\n"
        "    'trip_end_timestamp': pd.to_datetime('2022-01-01') + pd.to_timedelta(rng.integers(3600, 86400*30+3600, size=n), unit='s'),\n"
        "    'passenger_count': rng.integers(1, 6, size=n),\n"
        "    'trip_distance': (rng.random(n)*20).round(2),\n"
        "    'fare_amount': (rng.random(n)*50 + 2).round(2),\n"
        "})\n\n"
        "# Save locally\n"
        "sample_path = data_dir / 'chicago_taxi_sample.csv'\n"
        "df.to_csv(sample_path, index=False)\n"
        "logging.info(f'Saved sample dataset to {sample_path}')"
    )
)

# 5. Inspect Schema
cells.append(new_markdown_cell("## 2. Inspect Schema and Descriptive Statistics"))

cells.append(
    new_code_cell(
        "df = pd.read_csv(sample_path, parse_dates=['trip_start_timestamp', 'trip_end_timestamp'])\n"
        "df.info()"
    )
)

cells.append(new_code_cell("df.describe(include='all')"))

# 6. Missing Values and Anomalies
cells.append(new_markdown_cell("## 3. Missing Values and Anomalies"))

cells.append(
    new_code_cell(
        "# Missing values\n"
        "missing = df.isnull().sum()\n"
        "logging.info(f'Missing values per column:\\n{missing}')\n\n"
        "# Simple anomaly check: negative trip distance or fare\n"
        "anomalies = df[(df['trip_distance'] < 0) | (df['fare_amount'] < 0)]\n"
        "logging.info(f'Found {len(anomalies)} anomalies')"
    )
)

# 7. Visualizations
cells.append(new_markdown_cell("## 4. Visualize Distributions"))

cells.append(
    new_code_cell(
        "sns.histplot(df['trip_distance'], bins=30, kde=True)\n"
        "plt.title('Trip Distance Distribution')\n"
        "plt.show()"
    )
)

cells.append(
    new_code_cell("sns.boxplot(x=df['fare_amount'])\nplt.title('Fare Amount Boxplot')\nplt.show()")
)

# 8. Feature Engineering
cells.append(new_markdown_cell("## 5. Initial Feature Engineering"))

cells.append(
    new_code_cell(
        "df['trip_duration_minutes'] = (df['trip_end_timestamp'] - df['trip_start_timestamp']).dt.total_seconds() / 60\n"
        "df = df[df['trip_duration_minutes']>0]\n"
        "df['speed_mph'] = df['trip_distance'] / (df['trip_duration_minutes']/60)\n"
        "df['hour_of_day'] = df['trip_start_timestamp'].dt.hour\n"
        "df['day_of_week'] = df['trip_start_timestamp'].dt.dayofweek\n"
        "df.head()"
    )
)

# 9. Save Cleaned Data
cells.append(new_markdown_cell("## 6. Save Cleaned Data for Reuse"))

cells.append(
    new_code_cell(
        "clean_path = data_dir / 'chicago_taxi_cleaned.csv'\n"
        "df.to_csv(clean_path, index=False)\n"
        "logging.info(f'Cleaned dataset saved to {clean_path}')"
    )
)

# 10. Summary
cells.append(
    new_markdown_cell(
        "## 7. Summary\n"
        "- Data loaded and inspected\n"
        "- Missing values checked\n"
        "- Basic visualizations done\n"
        "- Features engineered: duration, speed, time components\n"
        "- Dataset saved for downstream ML tasks"
    )
)

# 11. Next Steps
cells.append(
    new_markdown_cell(
        "### Next Steps\n"
        "- Day 2: Reusable ETL pipeline using Pandera + logging\n"
        "- Day 3: Feature engineering system\n"
        "- Day 4: Data quality testing + Docker integration\n"
        "- Day 5: AWS SageMaker Data Wrangler lab replicating these steps"
    )
)

# ---------- Assign cells to notebook ----------
nb["cells"] = cells

# ---------- Write notebook ----------
output_path = Path("week1_day1.ipynb")
with open(output_path, "w") as f:
    nbf.write(nb, f)

print(f"Notebook written to {output_path}")
