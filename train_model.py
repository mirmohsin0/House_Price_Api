import json
import joblib
import numpy as np

from sklearn.linear_model import LinearRegression

with open("data/houses.json", "r") as file:
    houses = json.load(file)

X = []
y = []

for house in houses:
    X.append([
        house["area"],
        house["bedrooms"]
    ])

    y.append(house["price"])

X = np.array(X)
y = np.array(y)

model = LinearRegression()

model.fit(X, y)

joblib.dump(
    model,
    "app/house_model.pkl"
)

print("Model trained and saved successfully!")