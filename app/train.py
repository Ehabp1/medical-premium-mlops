import warnings
warnings.filterwarnings("ignore")
import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
from sklearn.metrics import mean_absolute_percentage_error, mean_squared_error, r2_score
from configure import EXPERIMENT, MODEL_NAME, TRACKING_URI
from training.load import load_data
from app.model import MODELS, build_pipeline
# Types skops must be told to trust, for the tree and KNN models we train ourselves
TRUSTED_TYPES = [
    "sklearn.tree._tree.Tree",
    "sklearn.neighbors._kd_tree.KDTree",
    "sklearn.metrics._dist_metrics.EuclideanDistance64",
]

def main():
    X_train, X_test, y_train, y_test = load_data()
    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment(EXPERIMENT)
    results = []

    for name, model in MODELS.items():
        with mlflow.start_run(run_name=name):
            pipe = build_pipeline(model)
            pipe.fit(X_train, y_train)
            pred = pipe.predict(X_test)
            metrics = {
                "MSE": mean_squared_error(y_test, pred),
                "R2": r2_score(y_test, pred),
                "MAPE": mean_absolute_percentage_error(y_test, pred),
            }
            mlflow.log_params(model.get_params())
            mlflow.log_metrics(metrics)
            info = mlflow.sklearn.log_model(
                pipe,
                name="model",
                input_example=X_train.head(3),
                skops_trusted_types=TRUSTED_TYPES,
            )
            results.append((metrics["R2"], name, info.model_uri))
            print(f"{name}: R2={metrics['R2']:.3f} MAPE={metrics['MAPE']:.3f}")

    r2, name, uri = max(results)
    version = mlflow.register_model(uri, MODEL_NAME).version
    MlflowClient().set_registered_model_alias(MODEL_NAME, "champion", version)
    print(f"Champion: {name} (R2={r2:.3f}, version {version})")

if __name__ == "__main__":
    main()