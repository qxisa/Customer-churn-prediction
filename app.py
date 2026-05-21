from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Churn Prediction API")

Instrumentator().instrument(app).expose(app)

try:
    model_pipeline = joblib.load('model_pipeline.pkl')
except FileNotFoundError:
    model_pipeline = None

class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float

@app.get("/health")
def health_check():
    if model_pipeline is None:
        raise HTTPException(status_code=503, detail="Model pipeline not loaded")
    return {"status": "healthy"}

@app.post("/predict")
def predict_churn(data: CustomerData):
    try:
        df = pd.DataFrame([data.model_dump()])
        prediction = model_pipeline.predict(df)
        probability = model_pipeline.predict_proba(df)[:, 1]
        return {
            "churn_prediction": int(prediction[0]),
            "churn_probability": float(probability[0])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
