# House Price Prediction API

A beginner Machine Learning API built using:

- FastAPI
- NumPy
- Scikit-learn
- JSON

## Features

- Train Linear Regression Model
- Predict House Prices
- JSON Request/Response
- Swagger Documentation

## Train Model

```bash
python train_model.py
```

## Run API

```bash
uvicorn app.main:app --reload
```

## Swagger Docs

http://127.0.0.1:8000/docs

## Example Request

```json
{
    "area": 1500,
    "bedrooms": 3
}
```

## Example Response

```json
{
    "predicted_price": 350000
}
```