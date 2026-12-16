"""Helper functions for the district rice yield project (EEE436, Group 5).

These functions use the same logic as the notebook `rice_yield_final_fixed.ipynb`,
which remains self-contained and runs from start to finish on its own.
Column names follow the notebook: District, Crop, Year, Yield.
"""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def add_lag_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add features that use only earlier seasons of the same district and crop."""
    df = df.sort_values(["District", "Crop", "Year"]).copy()
    g = df.groupby(["District", "Crop"])["Yield"]
    df["LagYield"] = g.shift(1)
    df["PastMeanYield"] = g.transform(lambda s: s.shift(1).expanding().mean())
    df["LagYieldChange"] = g.shift(1) - g.shift(2)
    df["TimeIndex"] = df["Year"] - df["Year"].min()
    return df


def rolling_origin_folds(frame: pd.DataFrame, n_folds: int):
    """Chronological folds: train on all earlier years, validate on one later year."""
    years = sorted(frame["Year"].unique())
    folds = []
    for validation_year in years[-n_folds:]:
        train_idx = np.where(frame["Year"] < validation_year)[0]
        valid_idx = np.where(frame["Year"] == validation_year)[0]
        if len(train_idx) and len(valid_idx):
            folds.append((train_idx, valid_idx))
    return folds


def recompute_anomalies(df: pd.DataFrame, n_test_years: int = 2) -> pd.DataFrame:
    """Recalculate climate anomalies using pre-test years only (avoids leakage)."""
    df = df.copy()
    past = df[df["Year"] < df["Year"].max() - n_test_years + 1].groupby(["District", "Crop"])
    keys = pd.MultiIndex.from_frame(df[["District", "Crop"]])
    specs = [("chirps_rain_total_mm", "chirps_rain_anom_mm", "z_rain_anom"),
             ("era_precip_total_mm", "era_precip_anom_mm", None),
             ("era_temp_mean_c", "era_temp_anom_c", "z_temp_anom"),
             ("era_sm_0_28_mean", "era_sm028_anom", "z_sm_anom")]
    for total, anomaly, z_name in specs:
        stats = past[total].agg(["mean", "std"])
        df[anomaly] = df[total].values - stats["mean"].reindex(keys).values
        if z_name:
            df[z_name] = df[anomaly].values / stats["std"].reindex(keys).values
    return df


def regression_metrics(y_true, y_pred) -> dict:
    """RMSE, MAE and R-squared, the metrics required for regression projects."""
    return {"RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
            "MAE": float(mean_absolute_error(y_true, y_pred)),
            "R2": float(r2_score(y_true, y_pred))}
