# End-to-End MLOps Breast Cancer Prediction API

## Project Highlights

- End-to-end MLOps workflow
- Random Forest machine learning model
- REST API with FastAPI
- MLflow experiment tracking
- Docker containerization
- GitHub Actions CI/CD

An end-to-end Machine Learning Operations (MLOps) project that trains, deploys, containerizes, and automatically tests a breast cancer prediction model.

## Key Skills Demonstrated

- Machine Learning model development
- REST API design with FastAPI
- Experiment tracking with MLflow
- Docker containerization
- CI/CD with GitHub Actions
- Version control with Git
- API testing and health monitoring

## Project Overview

This project predicts whether a breast tumor is malignant or benign using a Random Forest machine learning model trained on the Scikit-learn Breast Cancer dataset.

The goal of the project was to learn the complete MLOps lifecycle, including:

- Training a machine learning model
- Tracking experiments with MLflow
- Serving predictions with FastAPI
- Containerizing the application with Docker
- Automating builds and tests using GitHub Actions

## Technologies Used

### Programming Language

- Python 3.13

### Machine Learning

- Scikit-learn
- Random Forest Classifier
- Joblib

### API Development

- FastAPI
- Pydantic
- Uvicorn

### MLOps

- MLflow
- Docker
- Docker Compose
- GitHub Actions

### Version Control

- Git
- GitHub

## Project Structure

```text
MLOPS/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── train_model.py
├── cancer_model.pkl
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
├── .gitignore
│
├── mlruns/
├── tests/
```

## Architecture

```text
                   Training
                      │
                      ▼
          Random Forest Model
                      │
          Save cancer_model.pkl
                      │
                      ▼
              FastAPI Application
              ┌────────┴────────┐
              ▼                 ▼
         /predict           /health
              │
              ▼
         JSON Response
              │
              ▼
        Docker Container
              │
              ▼
      GitHub Actions (CI)
              │
              ▼
      Automated Build & Test
```

## Lessons Learned

Building this project gave me hands-on experience with:

- Developing REST APIs with FastAPI
- Tracking machine learning experiments with MLflow
- Containerizing applications using Docker
- Automating builds with GitHub Actions
- Using Git for version control and collaboration

## API Endpoints

### Home

**GET /**

Returns a welcome message indicating the API is running.

Example Response

```json
{
  "message": "Cancer prediction API is running"
}
```

---

### Health Check

**GET /health**

Checks whether the API and machine learning model are available.

Example Response

```json
{
  "status": "ok",
  "service": "cancer-api",
  "model_loaded": true
}
```

---

### Prediction

**POST /predict**

Predicts whether a breast tumor is malignant or benign.

Example Request

```json
{
  "features": [
    17.99,
    10.38,
    122.8,
    1001,
    0.1184,
    0.2776,
    0.3001,
    0.1471,
    0.2419,
    0.07871,
    1.095,
    0.9053,
    8.589,
    153.4,
    0.006399,
    0.04904,
    0.05373,
    0.01587,
    0.03003,
    0.006193,
    25.38,
    17.33,
    184.6,
    2019,
    0.1622,
    0.6656,
    0.7119,
    0.2654,
    0.4601,
    0.1189
  ]
}
```

Example Response

```json
{
  "prediction": 0,
  "diagnosis": "Malignant"
}
```

### Swagger UI

The API can be explored and tested interactively using Swagger.

![Swagger UI](images/swagger-ui.png)

## MLflow Experiment Tracking

MLflow is used to record training runs, model parameters, and evaluation metrics.

![MLflow](images/mlflow-experiments.png)

## Running the Project

### Clone the repository

```bash
git clone https://github.com/GodHolyJon/MLOPS.git
cd MLOPS
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the API

```bash
uvicorn app:app --reload
```

Open your browser:

```
http://127.0.0.1:8000/docs
```

Swagger UI will open automatically.

---

### Run with Docker

Build

```bash
docker build -t cancer-api .
```

Run

```bash
docker run -p 8000:8000 cancer-api
```

---

### Run with Docker Compose

```bash
docker compose up
```
## Containerization

The application is packaged into a Docker container for consistent deployment across environments.

![Docker](images/docker-desktop.png)

## Continuous Integration

Every push to the main branch automatically:

- Installs Python
- Installs project dependencies
- Builds the Docker image
- Verifies the project

![GitHub Actions](images/github-actions-success.png)

## Lessons Learned

Building this project helped me gain practical experience with:

- Train and save machine learning models using Scikit-learn
- Build REST APIs with FastAPI
- Track experiments and model metrics with MLflow
- Containerize applications using Docker and Docker Compose
- Use Git and GitHub for version control
- Create CI pipelines with GitHub Actions
- Troubleshoot merge conflicts, Docker issues, and deployment workflows

## Future Improvements

This project can be expanded in several ways:

- Deploy the API to a cloud platform (Azure, AWS, or Google Cloud)
- Use Kubernetes for container orchestration
- Implement automated model retraining
- Add model versioning using the MLflow Model Registry
- Add API authentication and authorization
- Monitor application and model performance
- Add comprehensive automated tests with pytest
- Create a web-based front end for predictions

## Author

**Jon Evans**

This project was created as part of my Machine Learning Engineering and MLOps learning journey to gain hands-on experience with modern machine learning deployment practices.