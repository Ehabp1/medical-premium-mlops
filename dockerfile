FROM python:3.10-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY configure.py .
COPY app/ app/
COPY training/ training/
COPY data/ data/

# run as a non-root user; /mlflow holds the MLflow database and model files
RUN useradd --create-home appuser \
    && mkdir /mlflow \
    && chown -R appuser /mlflow /code
USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]