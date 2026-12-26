"""Feature Engineering, Preprocessing, and Model Training for Uber & Lyft Price Prediction."""

import os
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create domain-specific features for ride-hailing pricing."""
    df = df.copy()
    df["is_peak_hour"] = (((df["hour"] >= 7) & (df["hour"] <= 9)) | ((df["hour"] >= 17) & (df["hour"] <= 20))).astype(int)
    df["is_rain"] = (df["precipIntensity"] > 0).astype(int)
    return df


def train_and_evaluate(
    clean_path: str = "data/processed/rideshare_clean.csv",
    model_path: str = "models/price_model.joblib",
) -> None:
    os.makedirs(os.path.dirname(model_path), exist_ok=True)

    print("1. Loading cleaned dataset...")
    df = pd.read_csv(clean_path)
    df = add_features(df)

    cat_cols = ["cab_type", "name", "source", "destination", "short_summary"]
    num_cols = [
        "distance",
        "hour",
        "precipIntensity",
        "precipProbability",
        "temperature",
        "humidity",
        "windSpeed",
        "visibility",
        "is_peak_hour",
        "is_rain",
        "surge_multiplier",
    ]

    X = df[cat_cols + num_cols]
    y = df["price"]

    print("2. Splitting into Train (80%) and Test (20%)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols),
        ]
    )

    models = {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor(
            n_estimators=50, max_depth=12, random_state=42, n_jobs=-1
        ),
        "HistGradientBoosting": HistGradientBoostingRegressor(
            max_iter=150, max_depth=8, learning_rate=0.08, random_state=42
        ),
    }

    best_name = None
    best_rmse = float("inf")
    best_pipeline = None

    print(f"\n{'Model':<22} {'RMSE ($)':<10} {'MAE ($)':<10} {'R2':<10}")
    print("-" * 52)

    for name, model in models.items():
        pipe = Pipeline([("preprocessor", preprocessor), ("model", model)])
        pipe.fit(X_train, y_train)
        preds = pipe.predict(X_test)

        rmse = float(np.sqrt(mean_squared_error(y_test, preds)))
        mae = float(mean_absolute_error(y_test, preds))
        r2 = float(r2_score(y_test, preds))

        print(f"{name:<22} {rmse:<10.4f} {mae:<10.4f} {r2:<10.4f}")

        if rmse < best_rmse:
            best_rmse = rmse
            best_name = name
            best_pipeline = pipe

    joblib.dump(best_pipeline, model_path)
    print(f"\nBest model: {best_name} (RMSE=${best_rmse:.4f}) -> saved to {model_path}")


if __name__ == "__main__":
    train_and_evaluate()
