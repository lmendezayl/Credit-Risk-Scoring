from fastapi import FastAPI
from ClientModel import Client
import mlflow

app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    model_uri = "models:/Credit_risk_model/latest"
    try:
        model = mlflow.sklearn.load_model(model_uri) 
        print("Modelo cargado exitosamente desde Model Registry")
    except Exception as e:
        print("Error al cargar el modelo Credit_risk_model: "{e})
@app.get("/")
def read_root():
    return {"program_name": "Credit Score Predictor", 
            "version": "a0.0.1"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/predict"):
async def predict(client: Client):
    data = pd.DataFrame([client.model_dump()])
    y_pred = model.predict_proba(client)
    return y_pred

