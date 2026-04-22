from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from .ClientModel import Client
import mlflow
import pandas as pd

@asynccontextmanager
async def lifespan(app: FastAPI):
    mlflow.set_tracking_uri("sqlite:///mlflow.db")
    model_uri = "models:/Credit_risk_model/latest"
    app.state.model = mlflow.sklearn.load_model(model_uri) 
    yield 
    app.state.model = None

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"program_name": "Credit Score Predictor", 
            "version": "a0.0.1"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/predict")
async def predict(client: Client, request: Request):
    data = pd.DataFrame([client.model_dump()])
    model = request.app.state.model
    y_pred = model.predict_proba(data)
    probabilidad = y_pred[0][1]
    return {"probabilidad": probabilidad,
            "riesgo": "alto" if probabilidad > 0.5 else "bajo"}

