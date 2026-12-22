import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Data
DATA_PATH = BASE_DIR / "data" / "Medicalpremium.csv"
TARGET = "PremiumPrice"
TEST_SIZE = 0.2
RANDOM_STATE = 42

# MLflow
TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000")
EXPERIMENT = "MedicalPremium_api"
MODEL_NAME = "medical_premium"
MODEL_URI = f"models:/{MODEL_NAME}@champion"