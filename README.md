# Breast Cancer Prediction API (MLOps)

## Project Overview

This project demonstrates an end-to-end MLOps workflow for deploying a machine learning model into production. It includes model training, a FastAPI REST API, containerization with Docker, CI/CD using GitHub Actions, and deployment to Kubernetes with health monitoring and automated testing.

## Features

- Machine learning prediction using Scikit-Learn
- REST API built with FastAPI
- Interactive Swagger API documentation
- Docker containerization
- Docker Compose support
- MLflow experiment tracking
- GitHub Actions CI pipeline
- Kubernetes deployment
- Rolling updates and rollback
- Readiness and liveness probes
- ConfigMap-based configuration
- Resource requests and limits
- Automated API testing with Pytest

## Technology Stack

| Category | Technology |
|----------|------------|
| Language | Python 3.13 |
| Machine Learning | Scikit-Learn |
| API Framework | FastAPI |
| Experiment Tracking | MLflow |
| Containerization | Docker |
| Orchestration | Kubernetes |
| CI/CD | GitHub Actions |
| Testing | Pytest |
| Version Control | Git |
| Container Registry | Docker Hub |

## Architecture

## Architecture

![MLOps Architecture](images/mlops-architecture.png)

The workflow begins with model training and experiment tracking. The trained model is served through FastAPI, packaged as a Docker image, tested through GitHub Actions, distributed through Docker Hub, and deployed to Kubernetes with scaling, configuration management, and health monitoring.

The workflow begins with training and saving the machine learning model. FastAPI loads the saved model and exposes prediction and health-check endpoints. Docker packages the application and its dependencies, GitHub Actions runs automated tests, and Kubernetes manages deployment, scaling, rolling updates, health monitoring, and runtime configuration.

## Project Structure

```text
MLOPS/
├── .github/
│   └── workflows/
│       └── ci.yml
├── images/
├── k8s/
│   ├── configmap.yaml
│   ├── deployment.yaml
│   └── service.yaml
├── tests/
│   └── test_app.py
├── app.py
├── cancer_model.pkl
├── docker-compose.yml
├── Dockerfile
├── README.md
├── requirements.txt
└── train_model.py
```
## Quick Start

### Clone the Repository

```bash
git clone https://github.com/GodHolyJon/MLOPS.git
cd MLOPS
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the API

```bash
uvicorn app:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

## Running with Docker

Build the Docker image:

```bash
docker build -t cancer-api .
```

Run the container:

```bash
docker run -p 8000:8000 cancer-api
```

---

## Running with Docker Compose

```bash
docker compose up --build
```

---

## Deploying to Kubernetes

Apply the Kubernetes manifests:

```bash
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Verify the deployment:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
```

Port-forward the service:

```bash
kubectl port-forward service/cancer-api-service 8000:8000
```
---

# API Examples

## Health Check

**Request**

```http
GET /health
```

**Response**

```json
{
    "status": "ok",
    "service": "cancer-api",
    "model_loaded": true
}
```

---

## Breast Cancer Prediction

**Request**

```http
POST /predict
```

**Example Request Body**

```json
{
  "features": [
    14.2,
    20.1,
    92.0,
    600.0,
    0.10,
    0.12,
    0.10,
    0.06,
    0.18,
    0.06,
    0.50,
    1.20,
    3.50,
    40.0,
    0.006,
    0.03,
    0.04,
    0.015,
    0.020,
    0.004,
    16.0,
    25.0,
    105.0,
    750.0,
    0.14,
    0.30,
    0.35,
    0.12,
    0.25,
    0.08
  ]
}
```

**Example Response**

```json
{
    "prediction": 1
}
```

---

# Testing

Run the automated test suite:

```bash
python3 -m pytest -v
```

Example output:

```text
============================= test session starts ==============================
tests/test_app.py::test_health_endpoint PASSED
tests/test_app.py::test_prediction_endpoint PASSED

============================== 2 passed ==============================
```

The automated tests verify:

- Health endpoint availability
- Model loading
- Prediction endpoint functionality
- API response structure

---

# Continuous Integration

Every push or pull request automatically triggers the GitHub Actions pipeline, which:

1. Checks out the repository
2. Installs project dependencies
3. Executes the automated Pytest suite
4. Builds the project successfully before deployment

This helps ensure code quality and catches regressions before deployment.
# Screenshots

## Swagger UI

![Swagger UI](images/swagger-ui.png)

---

## MLflow Experiment Tracking

![MLflow Experiments](images/mlflow-experiments.png)

---

## GitHub Actions CI Pipeline

![GitHub Actions](images/github-actions-success.png)

---

## Docker Desktop

![Docker Desktop](images/docker-desktop.png)

---

## Kubernetes Deployment

![Kubernetes Pods](images/kubernetes-pods.png)