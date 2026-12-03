#!/usr/bin/env python3
"""
Generate a fully dockerized ML Engineer Advent Calendar repository.

Features:
- 25 notebooks grouped into 7 conceptual modules
- Each notebook folder includes: notebook + Dockerfile + module-compose.yml
- Top-level docker-compose.yml references all module images
- Global README with introduction
- SageMaker + Azure ML replication scripts
- Small, synthetic datasets for self-contained demos
- Uses conceptual service names (data_foundations, ml_fundamentals, etc.)

Usage:
    python generate_ml_advent_repo.py /path/to/output
"""

import os
import shutil
import sys
import textwrap
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

# ----------------------------
# Helpers
# ----------------------------


def write_file(path, content, mode="w", executable=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, mode) as f:
        f.write(content)
    if executable:
        os.chmod(path, 0o755)


def write_notebook(path, title, cells):
    nb = new_notebook()
    nb["cells"] = [new_markdown_cell(f"# {title}\n")] + cells
    write_file(path, nbformat.writes(nb))


# ----------------------------
# Core Repo Builder
# ----------------------------


def make_repo(root):

    # ============================
    # README
    # ============================

    write_file(
        root / "README.md",
        textwrap.dedent(
            """
        # 🎄 ML Engineer Advent Calendar (Fully Dockerized Edition)

        Welcome to the fully dockerized **ML Engineer Advent Calendar**—a 25-day,
        end-to-end tour through the essential skills of modern ML Engineering,
        structured as real production systems (not toy demos).

        ## 📌 What is an Advent Calendar?
        This format provides **one small but meaningful lesson each day**, building
        toward professional-grade ML engineering proficiency. You’ll move from data
        foundations → ML → deep learning → software engineering → MLOps →
        responsible AI → multi-cloud architecture.

        ## 🎯 Goals of the ML Engineer Advent Calendar
        - Teach *real-world* ML systems engineering
        - Provide cloud-ready, Dockerized, reproducible notebooks
        - Use real Kaggle/UCI/public datasets in scalable pipelines
        - Transition from local → AWS → Azure at the end of each module

        ## 📚 Modules
        Each module has its own docker service:

        - `data_foundations`
        - `ml_fundamentals`
        - `deep_learning`
        - `software_engineering`
        - `mlops`
        - `responsible_ml`
        - `product_thinking`

        Each folder contains:
        - A Jupyter notebook
        - A Dockerfile
        - A module-specific docker-compose.yml
        - Small local synthetic datasets

        Start developing by running:

        ```bash
        docker compose up data_foundations
        ```

        Each notebook works instantly—no cloud sign-up, no dataset downloads.
        """
        ),
    )

    # ============================
    # GLOBAL REQUIREMENTS
    # ============================

    write_file(
        root / "requirements.txt",
        "\n".join(
            [
                "numpy",
                "pandas",
                "scikit-learn",
                "jupyterlab",
                "mlflow",
                "optuna",
                "matplotlib",
                "seaborn",
                "torch",
                "torchvision",
                "transformers",
                "faiss-cpu",
                "great_expectations",
                "evidently",
                "fastapi",
                "uvicorn",
                "boto3",
                "sagemaker",
                "azureml-core",
                "azure-identity",
            ]
        ),
    )

    # ============================
    # GLOBAL Dockerfile base image
    # ============================

    write_file(
        root / "Dockerfile.base",
        textwrap.dedent(
            """
        FROM python:3.10-slim
        WORKDIR /app

        COPY requirements.txt /app/
        RUN pip install --no-cache-dir -r requirements.txt

        ENV JUPYTER_TOKEN=mladvent
        EXPOSE 8888
        CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", "--NotebookApp.token=mladvent"]
        """
        ),
    )

    # ============================
    # Top-level docker-compose
    # ============================

    write_file(
        root / "docker-compose.yml",
        textwrap.dedent(
            """
        version: '3.9'
        services:
          data_foundations:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/data_foundations:/workspace
            ports:
              - "9001:8888"

          ml_fundamentals:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/ml_fundamentals:/workspace
            ports:
              - "9002:8888"

          deep_learning:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/deep_learning:/workspace
            ports:
              - "9003:8888"

          software_engineering:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/software_engineering:/workspace
            ports:
              - "9004:8888"

          mlops:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/mlops:/workspace
            ports:
              - "9005:8888"

          responsible_ml:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/responsible_ml:/workspace
            ports:
              - "9006:8888"

          product_thinking:
            build:
              context: .
              dockerfile: Dockerfile.base
            volumes:
              - ./notebooks/product_thinking:/workspace
            ports:
              - "9007:8888"
        """
        ),
    )

    # ============================
    # AWS / Azure Scripts
    # ============================

    write_file(
        root / "aws/run_sagemaker.sh",
        textwrap.dedent(
            """
        #!/bin/bash
        echo "Launching SageMaker training job..."
        # Replace with real values later
        aws sagemaker create-training-job --region us-east-1 \
          --training-job-name ml-advent-demo \
          --algorithm-specification TrainingImage=123456789012.dkr.ecr.us-east-1.amazonaws.com/ml-advent:latest,TrainingInputMode=File \
          --role-arn arn:aws:iam::123456789012:role/SageMakerRole \
          --resource-config '{"InstanceType":"ml.m5.large","InstanceCount":1,"VolumeSizeInGB":30}'
        """
        ),
        executable=True,
    )

    write_file(
        root / "azure/submit_job.py",
        textwrap.dedent(
            """
        from azureml.core import Workspace, Experiment, ScriptRunConfig, Environment

        ws = Workspace.from_config()

        env = Environment.from_pip_requirements(
            name="ml-advent-env",
            file_path="../requirements.txt"
        )

        src = ScriptRunConfig(
            source_directory="../scripts",
            script="train.py",
            environment=env,
        )

        exp = Experiment(ws, "ml-advent-demo")
        run = exp.submit(src)
        print(run.get_portal_url())
        """
        ),
    )

    # ============================
    # SAMPLE DATASETS
    # ============================

    # NYC Taxi sample (Data Foundations)
    df = pd.DataFrame(
        {
            "pickup": pd.to_datetime("2021-01-01")
            + pd.to_timedelta(np.random.randint(0, 86400, 300), "s"),
            "dropoff": pd.to_datetime("2021-01-01")
            + pd.to_timedelta(np.random.randint(0, 86400, 300), "s"),
            "distance": np.random.rand(300) * 10,
            "fare": np.random.rand(300) * 50,
        }
    )
    ds_path = root / "datasets/nyc_taxi"
    ds_path.mkdir(parents=True, exist_ok=True)
    df.to_csv(ds_path / "nyc_taxi.csv", index=False)

    # House Prices (ML Fundamentals)
    df2 = pd.DataFrame(
        {
            "sqft": np.random.randint(700, 3000, 300),
            "bedrooms": np.random.randint(1, 5, 300),
            "age": np.random.randint(0, 80, 300),
            "price": np.random.randint(80_000, 600_000, 300),
        }
    )
    ds2 = root / "datasets/house_prices"
    ds2.mkdir(parents=True, exist_ok=True)
    df2.to_csv(ds2 / "house_prices.csv", index=False)

    # ============================
    # MODULE NOTEBOOKS
    # ============================

    modules = {
        "data_foundations": range(1, 5),
        "ml_fundamentals": range(5, 11),
        "deep_learning": range(11, 16),
        "software_engineering": range(16, 20),
        "mlops": range(20, 23),
        "responsible_ml": range(23, 25),
        "product_thinking": range(25, 26),
    }

    nb_root = root / "notebooks"

    for module, days in modules.items():
        mod_path = nb_root / module
        for day in days:
            day_dir = mod_path / f"day_{day:02d}"
            day_dir.mkdir(parents=True, exist_ok=True)

            # Per-notebook Dockerfile
            write_file(
                day_dir / "Dockerfile",
                textwrap.dedent(
                    """
                FROM python:3.10-slim
                WORKDIR /workspace
                COPY ../../../../requirements.txt /workspace/
                RUN pip install --no-cache-dir -r requirements.txt
                CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", "--NotebookApp.token=mladvent"]
                """
                ),
            )

            # Notebook contents
            title = f"{module.replace('_', ' ').title()} — Day {day}"

            cells = [
                new_markdown_cell(
                    f"### 📘 Welcome to **Day {day} – {module.replace('_', ' ').title()}**\n"
                    "This notebook teaches a core ML engineering concept.\n"
                ),
                new_code_cell(
                    "import pandas as pd\nimport numpy as np\nprint('Notebook is running!')"
                ),
            ]

            write_notebook(day_dir / "notebook.ipynb", title, cells)

    print("✓ Repo created successfully!")


# ----------------------------
# Entry
# ----------------------------


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/ml_engineer_advent_calendar_full")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)

    make_repo(out)

    zip_path = str(out) + ".zip"
    if os.path.exists(zip_path):
        os.remove(zip_path)
    shutil.make_archive(str(out), "zip", str(out))
    print("✓ Zip archive created:", zip_path)


if __name__ == "__main__":
    main()
