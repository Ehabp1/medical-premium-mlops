from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Lasso, LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor

MODELS = {
    "LinearRegression": LinearRegression(),
    "SVR": SVR(),
    "DecisionTree": DecisionTreeRegressor(random_state=42),
    "RandomForest": RandomForestRegressor(n_estimators=200, random_state=42),
    "KNeighbors": KNeighborsRegressor(),
    "Lasso": Lasso(),
}

def build_pipeline(model):
    return Pipeline([("scaler", StandardScaler()), ("model", model)])