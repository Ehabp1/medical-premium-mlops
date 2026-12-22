import mlflow
import mlflow.sklearn
import pandas as pd

from configure import MODEL_URI, TRACKING_URI

mlflow.set_tracking_uri(TRACKING_URI)

def load_model():
    return mlflow.sklearn.load_model(MODEL_URI)

def predict(model, data: dict) -> float:
    return float(model.predict(pd.DataFrame([data]))[0])