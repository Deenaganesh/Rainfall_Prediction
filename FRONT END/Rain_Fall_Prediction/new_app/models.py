from pathlib import Path
import pickle
import warnings

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent


def _load_model(filename):
    model_path = BASE_DIR / filename
    if not model_path.exists():
        return None
    try:
        with model_path.open("rb") as model_file:
            with warnings.catch_warnings():
                warnings.filterwarnings(
                    "ignore",
                    category=UserWarning,
                )
                warnings.filterwarnings(
                    "ignore",
                    message=".*dtype\\(\\): align should be passed.*",
                    category=Warning,
                )
                return pickle.load(model_file)
    except Exception:
        return None


log = _load_model("rainfall_log.pkl")
dt = _load_model("rainfall_dt.pkl")
rf = _load_model("rainfall_rf.pkl")

data = pd.read_csv(BASE_DIR / "test_data.csv")
x = data.drop(["Unnamed: 0"], axis=1, errors="ignore")


def _fallback_predict_proba(test_data):
    # Keep app usable when model files are missing.
    score = float(np.mean(test_data))
    probability = 1.0 / (1.0 + np.exp(-score))
    probability = float(np.clip(probability, 0.05, 0.95))
    return np.array([[1 - probability, probability]])


def predict(algo, row):
    row_index = max(0, min(int(row), len(x) - 1))
    test_data = x.loc[row_index].values.reshape(1, -1)

    model_map = {"log": log, "dt": dt, "rf": rf}
    selected_model = model_map.get(algo)

    if selected_model is None:
        y_pred = _fallback_predict_proba(test_data)
    else:
        y_pred = selected_model.predict_proba(test_data)
    return y_pred[0]