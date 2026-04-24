from scripts.fechas import most_recent_date
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import binarize

import os
import mlflow
import pandas as pd
import argparse
from random import randint

raw_path = "data/raw"

def extract_data(fecha: str) -> pd.DataFrame:
    """
    Crea un DataFrame con los datos del archivo CSV a ser procesado.
    Toma una fecha como parámetro
    """
    path = raw_path + "/leads_" + fecha + ".csv"
    data = pd.read_csv(path)
    return data

def separate(data: pd.DataFrame):
    X = data.drop("default", axis=1)
    y = data["default"]
    return X, y


def train(X, y, seed=None):
    if seed is None:
        seed=randint(0,100)
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=seed)
    clf_model = RandomForestClassifier(class_weight="balanced", random_state=seed)
    clf_model.fit(X_train, y_train)
    return X_test, y_test, clf_model
     
def test(X_test, y_test, model):
    # y_pred es una matriz N x 2 con [P(x=0) | P(x=1)]
    y_pred = model.predict_proba(X_test)
    
    # precision pide (binario, binario)
    y_pred_bin = binarize(y_pred, threshold=0.5)[:, 1]
    precision = precision_score(y_test, y_pred_bin)
    # rocauc pide vector de proba de que ocurra ( P(x=1) ) 
    rc_score = roc_auc_score(y_test, y_pred[:, 1])
    return precision, rc_score

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="train.py", description="Script para entrenar al modelo de prediccion de default")
    parser.add_argument('-f', '--fecha', type=str, default=most_recent_date())
    parser.add_argument('-s', '--seed',  type=int)
    args = parser.parse_args()
    
    data = extract_data(args.fecha)
    X, y = separate(data)

    tracking_uri = f"sqlite:///{os.path.abspath('mlflow.db')}"
    artifact_location = f"sqlite:///{os.path.abspath('mlruns')}"
    experiment_name = "Credit_risk_scoring"
    
    mlflow.set_tracking_uri(tracking_uri)

    try:
        mlflow.create_experiment(experiment_name, artifact_location=artifact_location)
    except mlflow.exceptions.MlflowException:
        pass

    mlflow.set_experiment(experiment_name)
    
    with mlflow.start_run(run_name=f"RF_Lote_{args.fecha}"):
        X_test, y_test, model = train(X, y, args.seed)
        precision, rc_score = test(X_test, y_test, model)

        mlflow.log_metric("precision", precision)
        mlflow.log_metric("roc_auc", rc_score)

        mlflow.log_param("fecha_lote", args.fecha)
        
        mlflow.sklearn.log_model(model, "random_forest_model", registered_model_name="Credit_risk_model")
