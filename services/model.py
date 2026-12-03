from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

from services.data import load_dataset, FEATURES, TARGETS
PROJECT_ROOT = Path(__file__).resolve().parents[1]
ARTIFACT_DIR = PROJECT_ROOT / "artifacts"
ARTIFACT_DIR.mkdir(exist_ok=True) 

def _build_pipeline(model_type):
    if model_type == "Multiple Linear Regression":
        return Pipeline([
            ("scaler", StandardScaler()),
            ("regressor", LinearRegression()),
            ])
    if model_type == "Polynomial Regression (degree 3)":
        return Pipeline([
            ("polynomial", PolynomialFeatures(degree=3, include_bias=False)),
            ("scaler", StandardScaler()),
            ("regressor", LinearRegression()),
            ])
    if model_type == "XGBoost":
       return Pipeline([
           ("regressor", XGBRegressor( n_estimators=100, learning_rate=0.05, max_depth=5, random_state=42, objective="reg:squarederror")),
           ])
       raise ValueError(f"Unsupported model type: {model_type}")

def train_models():
    df = load_dataset()
    required = FEATURES + TARGETS
    missing = [column for column in required if column not in df.columns]

    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    results = []
    saved_models = {}
    predictions_data = {}

    for target in TARGETS:
        X = df[FEATURES].copy()

        if target in X.columns:
            X = X.drop(columns=[target])

        y = df[target]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        for model_type in [
            "Multiple Linear Regression",
            "Polynomial Regression (degree 3)",
            "XGBoost",
        ]:
            pipeline = _build_pipeline(model_type)
            pipeline.fit(X_train, y_train)

            predictions = pipeline.predict(X_test)

            mse = mean_squared_error(y_test, predictions)

            results.append({
                "Target": target,
                "Model": model_type,
                "MAE": mean_absolute_error(y_test, predictions),
                "MSE": mse,
                "RMSE": np.sqrt(mse),
                "R²": r2_score(y_test, predictions),
            })

            saved_models[(target, model_type)] = pipeline

            # Store actual and predicted values
            predictions_data[(target, model_type)] = {
                "actual": y_test,
                "predicted": predictions,
            }

    results_df = pd.DataFrame(results)

    # Select the best model for each target
    best_rows = results_df.loc[
        results_df.groupby("Target")["RMSE"].idxmin()
    ]

    residuals_list = []

    for _, row in best_rows.iterrows():
        target = row["Target"]
        model_type = row["Model"]

        key = (target, model_type)

        # Save the best model
        model_path = ARTIFACT_DIR / f"best_model_{target}.joblib"
        joblib.dump(saved_models[key], model_path)

        # Retrieve predictions from the best model
        actual = predictions_data[key]["actual"]
        predicted = predictions_data[key]["predicted"]

        # Calculate residuals
        residuals = actual.to_numpy() - predicted

        residuals_df = pd.DataFrame({
            "Target": target,
            "Model": model_type,
            "Actual": actual.to_numpy(),
            "Predicted": predicted,
            "Residual": residuals,
        })

        residuals_list.append(residuals_df)

    residuals_df = pd.concat(residuals_list, ignore_index=True)

    best_models_df = best_rows[["Target", "Model", "RMSE", "R²"]]

    return results_df, best_models_df, residuals_df


def load_best_model(target):
    model_path = ARTIFACT_DIR / f"best_model_{target}.joblib"
    if not model_path.exists():
        return None
    return joblib.load(model_path)

def predict(target, at, ap, ah, afdp, gtep, tit, tat, cdp, tey=None):
    model = load_best_model(target)
    if model is None:
        raise FileNotFoundError(
            f"No trained model found for {target}. Train the models first."
        )
    input_data = {
        "AT": at,
        "AP": ap,
        "AH": ah,
        "AFDP": afdp,
        "GTEP": gtep,
        "TIT": tit,
        "TAT": tat,
        "CDP": cdp,
        "TEY": tey
    }
    # Remove the selected target from the predictors
    input_data.pop(target, None)
    input_df = pd.DataFrame([input_data])
    return float(model.predict(input_df)[0])
