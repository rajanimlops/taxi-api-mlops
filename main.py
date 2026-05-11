from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Taxi Fare Prediction API")

class TaxiRequest(BaseModel):
    distance: float
    duration: float
    passengers: int

@app.get("/")
def home():
    return {"message": "Taxi Fare Prediction API - MLOps Project"}

@app.post("/predict")
def predict_fare(data: TaxiRequest):
    fare = 2.5 + (data.distance * 1.2) + (data.duration * 0.3) + (data.passengers * 1.0)
    return {
        "predicted_fare": round(fare, 2),
        "currency": "USD"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)


