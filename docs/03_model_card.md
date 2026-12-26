# 03. Model Card & Evaluation Report

## Model Overview
- **Task:** Regression — predicting `price` (USD) for Uber & Lyft rides in Boston, MA.
- **Dataset:** `data/processed/rideshare_clean.csv` (`637,976` rows).
- **Train/Test Split:** 80% train (`510,380` rows) / 20% test (`127,596` rows), `random_state=42`.
- **Feature Engineering:** Added `is_peak_hour` (07:00–09:00, 17:00–20:00) and `is_rain` (`precipIntensity > 0`).
- **Preprocessing:** `StandardScaler` for numerical features; `OneHotEncoder(handle_unknown="ignore")` for categorical features.

## Benchmark Results (Test Set)

| Model | RMSE (USD) | MAE (USD) | $R^2$ |
| :--- | :---: | :---: | :---: |
| `LinearRegression` (Baseline) | `$2.4937` | `$1.7493` | `0.9287` |
| `RandomForestRegressor` | `$1.7245` | `$1.1444` | `0.9659` |
| **`HistGradientBoostingRegressor`** *(Selected)* | **`$1.6689`** | **`$1.1001`** | **`0.9681`** |

## Artifact Location
- Saved pipeline: `models/price_model.joblib`
- Training script: `src/train.py`

## Limitations & Responsible Use
- Trained on historical Boston data (Nov–Dec 2018); tariff structures in other cities or years may differ.
- In this dataset, `surge_multiplier > 1.0` is only recorded for Lyft rides.
