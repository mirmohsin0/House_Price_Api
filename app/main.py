from fastapi import FastAPI
import numpy as np

from app.model import model
from app.schemas import (
    HouseRequest,
    PredictionResponse
)

app = FastAPI(
    title="House Price Prediction API",
    description="Predict house prices using Linear Regression",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "House Price Prediction API"
    }


@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(data: HouseRequest):

    features = np.array([
        [
            data.area,
            data.bedrooms
        ]
    ])

    prediction = model.predict(features)

    return PredictionResponse(
        predicted_price=round(
            float(prediction[0]),
            2
        )
    )