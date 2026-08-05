"""
Loan Prediction - Inference Module.

Loads the trained Random Forest pipeline produced by
:mod:`src.prediction.train_model` and exposes a reusable prediction
function::

    from src.prediction.predict import predict_loan

    result = predict_loan({"customer_age": 35, ...})

The returned dictionary contains the raw prediction, its human-readable
label, class probabilities, and any warnings raised during inference.
"""

from __future__ import annotations

import os
from typing import Any, Dict, List, Optional, Union

import joblib
import pandas as pd

from src.utils.config import MODELS_DIR

# ----------------------------------------------------------------------
# Constants
# ----------------------------------------------------------------------
MODEL_FILENAME = "loan_prediction.pkl"
MODEL_PATH = os.path.join(MODELS_DIR, MODEL_FILENAME)

InputData = Union[Dict[str, Any], pd.DataFrame, List[Dict[str, Any]]]


# ----------------------------------------------------------------------
# Model loading (cached)
# ----------------------------------------------------------------------
def _load_artifact(
    model_path: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Load the serialised model artifact from disk.

    Parameters
    ----------
    model_path : str or None
        Path to the joblib artifact. Defaults to the configured model
        location.

    Returns
    -------
    Dict[str, Any]
        The loaded artifact dictionary.

    Raises
    ------
    FileNotFoundError
        If the model file does not exist.
    """
    path = model_path or MODEL_PATH

    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Trained model not found at: {path}. "
            "Please run `python -m src.prediction.train_model` first."
        )

    return joblib.load(path)


# ----------------------------------------------------------------------
# Public inference function
# ----------------------------------------------------------------------
def predict_loan(
    input_data: InputData,
    model_path: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Predict the loan status for one or more customer records.

    Parameters
    ----------
    input_data : dict, list of dict, or pandas.DataFrame
        A single record (dict), multiple records (list of dict), or a
        DataFrame containing the model's feature columns.
    model_path : str or None
        Optional path to a trained model artifact. Defaults to the
        configured model location.

    Returns
    -------
    Dict[str, Any]
        A dictionary containing:
        - ``prediction``: the input prediction(s) as a list of raw ints
        - ``label``: the human-readable label for single-record calls
        - ``probabilities``: class probabilities for single-record calls
        - ``classes``: the class label order
        - ``warnings``: a list of non-fatal issues encountered

    Raises
    ------
    FileNotFoundError
        If the model artifact is missing.
    ValueError
        If required columns are missing from the input data.
    """
    warnings: List[str] = []

    # ------------------------------------------------------------------
    # 1. Load the model artifact
    # ------------------------------------------------------------------
    try:
        artifact = _load_artifact(model_path)
    except FileNotFoundError as exc:
        raise FileNotFoundError(str(exc)) from exc

    pipeline = artifact["pipeline"]
    label_encoder = artifact["label_encoder"]
    feature_columns: List[str] = artifact["feature_columns"]
    classes = list(label_encoder.classes_)

    # ------------------------------------------------------------------
    # 2. Normalise the input into a DataFrame
    # ------------------------------------------------------------------
    try:
        if isinstance(input_data, pd.DataFrame):
            frame = input_data.copy()
        elif isinstance(input_data, dict):
            frame = pd.DataFrame([input_data])
        elif isinstance(input_data, list):
            frame = pd.DataFrame(input_data)
        else:
            raise TypeError(
                "input_data must be a dict, a list of dicts, or a "
                "pandas.DataFrame."
            )
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Invalid input data: {exc}") from exc

    if frame.empty:
        raise ValueError("input_data is empty; nothing to predict.")

    # ------------------------------------------------------------------
    # 3. Validate required columns
    # ------------------------------------------------------------------
    missing = [c for c in feature_columns if c not in frame.columns]
    if missing:
        raise ValueError(
            f"Missing required columns: {missing}. "
            f"Expected columns: {feature_columns}"
        )

    record_count = len(frame)
    is_single = record_count == 1

    # ------------------------------------------------------------------
    # 4. Prepare features (keep only the columns the model expects)
    # ------------------------------------------------------------------
    X = frame[feature_columns].copy()

    # Warn about non-numeric values that cannot be coerced.
    numeric_features = [
        c for c in feature_columns
        if X[c].dtype == object and _is_numeric_like(X[c])
    ]
    for col in numeric_features:
        coerced = pd.to_numeric(X[col], errors="coerce")
        if coerced.isna().any():
            warnings.append(
                f"Column '{col}' contained non-numeric values that were "
                "converted to NaN and imputed."
            )
        X[col] = coerced

    # ------------------------------------------------------------------
    # 5. Run the prediction
    # ------------------------------------------------------------------
    try:
        y_pred = pipeline.predict(X)
        y_proba = pipeline.predict_proba(X)
    except Exception as exc:  # noqa: BLE001 - surface a clear message
        raise ValueError(f"Prediction failed during inference: {exc}") from exc

    predictions: List[int] = [int(v) for v in y_pred]
    labels: List[str] = [str(label_encoder.inverse_transform([p])[0]) for p in predictions]

    result: Dict[str, Any] = {
        "prediction": predictions[0] if is_single else predictions,
        "label": labels[0] if is_single else labels,
        "probabilities": (
            y_proba[0].tolist() if is_single else y_proba.tolist()
        ),
        "classes": classes,
        "warnings": warnings,
    }

    return result


def _is_numeric_like(series: pd.Series) -> bool:
    """
    Heuristically determine whether a string/object series can be coerced
    to numeric.

    Parameters
    ----------
    series : pd.Series
        The column to inspect.

    Returns
    -------
    bool
        True if a successful coercion leaves any non-null values.
    """
    coerced = pd.to_numeric(series, errors="coerce")
    return bool(coerced.notna().any())


# ----------------------------------------------------------------------
# Convenience loader for interactive / dashboard use
# ----------------------------------------------------------------------
def load_model(
    model_path: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Load the trained model artifact and return it for direct use.

    Parameters
    ----------
    model_path : str or None
        Optional path to the model artifact.

    Returns
    -------
    Dict[str, Any]
        The loaded artifact dictionary.
    """
    return _load_artifact(model_path)
