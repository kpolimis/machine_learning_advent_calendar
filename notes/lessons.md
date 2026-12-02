
# 🎄 **ML Engineer Advent Calendar — Weekly Concepts & Daily Lessons**

Each week uses **one dataset**, teaches a **full ML engineering skill area**, and ends with a **Friday AWS/SageMaker port**.

---

# **📅 Week 01 – Data Foundations (UCI: Wine Quality)**

Focus → Data engineering, validation, ETL, schema, feature store basics.
Dataset is small and clean → friction-free for foundational concepts.

### **Day 1 — Intro to the Calendar + Data Loading & Schema Design**

* What is this Advent Calendar?
* How ML engineers work with data foundations
* Load dataset, understand schema, column types, data dictionary
* Basic checks: shape, summary, nulls
* Create your first reusable `data_loader.py`

### **Day 2 — Exploratory Data Analysis + Data Validation**

* Visual summaries
* Profile report
* Integrity checks (ranges, types)
* Great Expectations mini-suite

### **Day 3 — Feature Engineering Foundations**

* Transformations: scaling, encoding, polynomial expansion
* Train/test leakage discussion
* Build a reproducible sklearn `Pipeline`

### **Day 4 — ETL Workflows & Orchestration (local)**

* Build an ETL job script
* CLI interface
* Save clean dataset to `./data/processed`
* Mini orchestration using Python `Path`, `argparse`, and shell scripts

### **Day 5 — AWS Friday: S3 Buckets + SageMaker Processing Job**

* Create bucket
* Create IAM role
* Upload raw dataset
* Run a SageMaker Processing Job to generate features
* Store output back to S3
* Local vs cloud pipelines

---

# **📅 Week 02 – Classical ML Foundations (Kaggle: House Prices)**

Focus → Regression ML modeling, feature engineering, HPO, metrics.

### **Day 6 — Regression Modeling Foundations**

* Problem framing
* Baseline model: linear regression
* Metrics (RMSE, MAE, R²)

### **Day 7 — Feature Engineering for Tabular Regression**

* Handling missing data
* One-hot encoding
* Normalization
* Feature importance

### **Day 8 — Model Selection & Evaluation**

* Cross-validation
* Regularization: Ridge/Lasso
* Error analysis

### **Day 9 — Hyperparameter Optimization**

* GridSearchCV
* Randomized search
* Bayesian intro with `skopt`

### **Day 10 — AWS Friday: Training Job on SageMaker**

* Pack model into S3
* Write a `train.py` for SageMaker
* Launch a Training Job
* Download artifacts locally

---

# **📅 Week 03 – Deep Learning Foundations (CIFAR-10)**

Focus → CNNs, data augmentation, PyTorch training loops, distributed training.

### **Day 11 — Intro to Deep Learning + PyTorch Basics**

* Forward pass
* Loss functions
* Optimizers
* Simple MLP on CIFAR-10

### **Day 12 — Convolutional Neural Networks**

* Build a small CNN
* Train → evaluate → plot metrics
* Save model weights

### **Day 13 — Data Augmentation + Regularization**

* Random crop, flip, normalization
* Dropout
* Early stopping

### **Day 14 — Accelerating Training & Profiling**

* GPU vs CPU
* Mixed precision
* Training profiling tools

### **Day 15 — AWS Friday: SageMaker Distributed Training**

* Create training image URI
* Upload data
* Launch distributed PyTorch training job

---

# **📅 Week 04 – NLP Foundations (Kaggle: Disaster Tweets)**

Focus → Text preprocessing, classical NLP, transformers, fine-tuning.

### **Day 16 — Text Cleaning & Tokenization**

* Tokenization
* Stopwords
* TF–IDF baseline model

### **Day 17 — Classification with Logistic Regression & TF-IDF**

* Pipeline
* Metrics
* Error analysis

### **Day 18 — Intro to Transformers (HuggingFace)**

* Tokenizers
* Embeddings
* Inference demo

### **Day 19 — Fine-Tuning BERT**

* Training loop
* GPU usage
* Model saving

### **Day 20 — AWS Friday: JumpStart + SageMaker Text Classification**

* Use a JumpStart pretrained model
* Deploy real-time endpoint
* Test with sample tweets

---

# **📅 Week 05 – Software Engineering for ML (Titanic)**

Focus → Docker, APIs, CI/CD, testing, packaging.

### **Day 21 — Writing Clean ML Code**

* Project structure
* `src/` layout
* Basic tests with `pytest`

### **Day 22 — Containers for ML**

* Dockerfile for inference
* Dockerfile for training
* docker-compose

### **Day 23 — Building an Inference API**

* FastAPI `predict` endpoint
* Pydantic models
* Local testing

### **Day 24 — CI/CD for ML**

* GitHub Actions
* Linting, formatting
* Build image + push to registry

### **Day 25 — AWS Friday: Deploy API on Lambda + API Gateway**

* Package FastAPI into Lambda
* Deploy via SAM or CDK
* Endpoint test
* Logging + monitoring

---

# **📅 Week 06 – MLOps + Monitoring (Credit Card Fraud)**

Focus → Model drift, data drift, monitoring, automated retraining.

### **Day 26 — Model Drift Basics**

* What is drift?
* Drift detection metrics
* Simple drift monitoring notebook

### **Day 27 — Data Quality Monitoring**

* Schema tests
* Null spikes
* Distribution changes

### **Day 28 — Batch Inference Pipelines**

* Offline scoring
* Parquet outputs
* Job runner script

### **Day 29 — Model Registry**

* MLflow registration
* Loading previous versions

### **Day 30 — AWS Friday: SageMaker Pipelines + Model Registry**

* Create Pipeline
* Steps: preprocess → train → evaluate → register
* Automatically deploy if metrics improve

---

# **📅 Week 07 – Responsible AI (Jigsaw Toxicity)**

Focus → fairness, bias, ethics, SHAP, explainability.

### **Day 31 — Intro to Responsible AI**

* Definitions
* Types of bias
* Fairness metrics

### **Day 32 — Explainability**

* SHAP
* LIME
* Feature attribution

### **Day 33 — Bias Evaluation**

* Group fairness
* Subgroup analysis
* Bias tradeoffs

### **Day 34 — Mitigation Strategies**

* Reweighing
* Threshold adjustment
* Adversarial debiasing

### **Day 35 — AWS Friday: SageMaker Clarify**

* Bias reports
* Explainability reports
* Dashboard walkthrough

---

# **📅 Week 08 – Product Thinking & Forecasting (Rossmann Sales)**

Focus → Business metrics, forecasting, stakeholder communication.

### **Day 36 — Business Framing**

* Problem decomposition
* KPIs
* Data strategy

### **Day 37 — Time-Series Preprocessing**

* Calendar/lag features
* Stationarity
* Splits

### **Day 38 — Forecasting Models**

* ARIMA
* Prophet
* Feature-driven forecasting

### **Day 39 — Evaluation & Decision-Making**

* MAPE, wMAPE
* Scenario modeling
* Business impact calculations

### **Day 40 — AWS Friday: Forecasting on SageMaker**

* DeepAR model
* Training job
* Produce forecasts
* Share results
