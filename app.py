from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import logging

app = FastAPI()

model = joblib.load("cancer_model.pkl")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PredictionRequest(BaseModel):
    features: list[float]


@app.get("/")
def home():
    return {"message": "Cancer prediction API version 2 is running"}


@app.get("/health")
def health():
    logger.info("Health check requested.")

    return {
        "status": "ok",
        "service": "cancer-api",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict(request: PredictionRequest):

    logger.info("Prediction request received.")
    prediction = model.predict([request.features])

    label = "Benign" if prediction[0] == 1 else "Malignant"
    logger.info(f"Prediction completed: {label}")
    logger.info(f"Received {len(request.features)} features.")
    return {
        "prediction": int(prediction[0]),
        "diagnosis": label
    }