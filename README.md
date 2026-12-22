# Medical Premium Prediction

An end-to-end machine learning project that predicts a person's medical insurance premium from health information. It covers training, experiment tracking, a model registry, a web app and Docker.

![Form](D:\projects\end to end\docs\app.png)
![Form](D:\projects\end to end\docs\comparisson.png)

## Features

- Trains and compares **6 regression models** (LinearRegression, SVR, DecisionTree, RandomForest, KNeighbors, Lasso)
- Logs every run, its parameters and metrics (MSE, R2, MAPE) with **MLflow**
- Registers the best model by R2 as `medical_premium` with the alias `champion`
- Serves predictions with **FastAPI**, through a web form and a `/predict` endpoint
- Runs as three **Docker** containers: MLflow server, training job and API

## Tech stack

Python, scikit-learn, pandas, MLflow, FastAPI, Docker Compose, uv

## Project structure

```
configure.py            settings (data path, MLflow address, model name)
training/            load.py, model.py, train.py
app/                 main.py (routes), model.py (load model), schemas.py (input checks), static/index.html
predict.py           predict from a script, without the API
data/                Medicalpremium.csv
Dockerfile           one image used by all services
docker-compose.yml   mlflow, train and api services
```

## Run with Docker

Requires Docker Desktop.

```bash
docker compose up -d --build mlflow api
docker compose run --rm train
docker compose restart api
```

- Web form: http://localhost:8000
- API docs: http://localhost:8000/docs
- MLflow UI: http://localhost:5000

Training registers the best model. The restart makes the API load it.

## Run without Docker

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run mlflow server --backend-store-uri sqlite:///mlflow.db --artifacts-destination ./mlartifacts --port 5000
uv run python -m training.train
uv run uvicorn app.main:app --reload
```

## API example

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"Age":45,"Diabetes":0,"BloodPressureProblems":0,"AnyTransplants":0,"AnyChronicDiseases":0,"Height":170,"Weight":70,"KnownAllergies":0,"HistoryOfCancerInFamily":0,"NumberOfMajorSurgeries":0}'
```

Returns: `{"premium_price": ...}`

## Input fields

| Field | Meaning |
|---|---|
| Age | years |
| Height / Weight | cm / kg |
| Diabetes, BloodPressureProblems, AnyTransplants, AnyChronicDiseases, KnownAllergies, HistoryOfCancerInFamily | 1 = yes, 0 = no |
| NumberOfMajorSurgeries | count |

## Results

![Form](D:\projects\end to end\docs\results.png)

## What I learned

- Turning a notebook into modules (load, model, train)
- Tracking experiments and versioning models with MLflow
- Serving a model with FastAPI and validating input
- Containerizing a multi-service app with Docker Compose

## Dataset

kaggle Dataset:(https://www.kaggle.com/datasets/tejashvi14/medical-insurance-premium-prediction)