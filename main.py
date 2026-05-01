from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("models/model.pkl")


@app.get("/")
def home():
    return {"message": "Student Performance Prediction API Running"}


@app.post("/predict")
def predict(data: dict):
    values = np.array(list(data.values())).reshape(1, -1)
    prediction = model.predict(values)[0]

    return {
        "prediction": int(prediction),
        "result": "Pass" if prediction == 1 else "Fail"
    }