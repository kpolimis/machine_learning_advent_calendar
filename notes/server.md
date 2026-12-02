In this project structure, `server.py` belongs inside the **API service folder** that is copied by `Dockerfile.api`.

Following the folder layout we’ve been using:

```
/scripts
    /api
        server.py           <-- FastAPI entrypoint
        (optional other files: utils.py, models.py, etc.)
/notebooks
/datasets
/models                  <-- trained models (can be volume mounted)
Dockerfile.api
Dockerfile.base
docker-compose.yml
requirements.txt
```

**Key points:**

* `Dockerfile.api` does:

```dockerfile
COPY scripts/api /app/scripts/api
```

* So anything inside `/scripts/api` on your host will appear inside `/app/scripts/api` in the container.
* `uvicorn` runs:

```bash
uvicorn scripts.api.server:app --host 0.0.0.0 --port 8000
```

* `scripts.api.server:app` points to the `app` object in `server.py` inside that folder.

### **Key Features**

1. **Auto-generates a synthetic model** if none exists → works immediately.
2. **`/health` endpoint** → checks container health.
3. **`/predict` endpoint** → expects a list of 10 features and returns prediction + probabilities.
4. **`/sample` endpoint** → generates small synthetic dataset for testing API.
5. **Can be used immediately in Docker** with the `Dockerfile.api` from earlier.

---

### **Quick Test (after building Docker container)**

```bash
docker build -t ml-advent-api .
docker run -p 8000:8000 ml-advent-api
```

Then in another terminal:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"features":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0]}'
curl http://localhost:8000/sample?n=3
```

---
