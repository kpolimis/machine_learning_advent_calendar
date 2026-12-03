```yaml
services:
  api:
    build:
      context: .
      dockerfile: Dockerfile.api
    container_name: ml_advent_api
    ports:
      - "8000:8000"
    volumes:
      - ./models:/app/models
      - ./scripts/api:/app/scripts/api
    environment:
      - MODEL_PATH=/app/models/model.joblib
      - LOG_LEVEL=INFO
    restart: unless-stopped

  notebooks:
    build:
      context: .
      dockerfile: Dockerfile.base
    container_name: ml_advent_notebooks
    ports:
      - "8888:8888"
    volumes:
      - ./notebooks:/app/notebooks
      - ./datasets:/app/datasets
    command: >
      jupyter lab
      --ip=0.0.0.0
      --port=8888
      --no-browser
      --allow-root
    environment:
      - PYTHONUNBUFFERED=1
    restart: unless-stopped

  mlflow:
    image: mlflow/mlflow:2.6.0
    container_name: ml_advent_mlflow
    ports:
      - "5000:5000"
    environment:
      - MLFLOW_TRACKING_URI=http://0.0.0.0:5000
      - MLFLOW_ARTIFACT_URI=/mlflow/artifacts
    volumes:
      - ./mlruns:/mlflow/artifacts
    command: mlflow server --host 0.0.0.0 --port 5000 --default-artifact-root /mlflow/artifacts
    restart: unless-stopped

volumes:
  mlflow_data:
```

---

### **Key Features**

1. **`api` service**
   * Uses `Dockerfile.api`
   * Maps `/models` so you can update models without rebuilding
   * Mounts API source for live development
2. **`notebooks` service**
   * Uses `Dockerfile.base`
   * Maps `/notebooks` and `/datasets` for editing and running notebooks
   * Runs Jupyter Lab on port 8888
3. **`mlflow` service**
   * Ready to track experiments for all notebooks or training runs
   * Maps local folder `mlruns` for artifact storage
   * Can be accessed at `http://localhost:5000`

---

### **Usage**

```bash
# Build and start all services
docker-compose up --build

# Access API: http://localhost:8000
# Access Jupyter Lab: http://localhost:8888
# Access MLFlow: http://localhost:5000
```

---

### ✅ **Next Steps**

* Ensure `/models/model.joblib` exists or the API will generate a synthetic model automatically.
* Notebooks can now call the API at `http://api:8000/predict` if needed from the same Docker network.
* MLFlow is optional but already integrated for experiment tracking.
