from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.load_model import load_model, predict
from app.schema import PatientData

state = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    state["model"] = load_model()
    yield

app = FastAPI(title="Medical Premium API", lifespan=lifespan)

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def make_prediction(data: PatientData):
    return {"premium_price": predict(state["model"], data.model_dump())}