"""
Loan Prediction - Model Training Module.

Train a Random Forest Classifier on the LoanLens AI bank loan dataset
and persist the fitted pipeline (including preprocessing steps) so that
it can be reused later for inference.

The trained artifact is saved as ``models/loan_prediction.pkl`` and
contains everything needed to make predictions:

* the full ``sklearn.pipeline.Pipeline`` (preprocessor + classifier)
* the target label encoder
* the expected feature column names

Run this module directly to train the model::

    python -m src.prediction.train_model
"""

from __future__ import annotations

import os
from typing import Any, Dict, List, Optional, Tuple

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler

from src.utils.config import (
    MODELS_DIR,
    PROCESSED_DATA_DIR,
    RAW_DATA_DIR,
    TARGET_COLUMN,
)

# ----------------------------------------------------------------------
# Constants
# ----------------------------------------------------------------------
MODEL_FILENAME = "loan_prediction.pkl"
MODEL_PATH = os.path.join(MODELS_DIR, MODEL_FILENAME)

RAW_CSV = os.path.join(RAW_DATA_DIR, "bank_loan.csv")
CLEANED_CSV = os.path.join(PROCESSED_DATA_DIR, "cleaned_bank_loan.csv")

# Columns used as model features (customer_id is an identifier and is
# deliberately excluded from modelling).
FEATURE_COLUMNS: List[str] = [
    "customer_age",
    "customer_income",
    "home_ownership",
    "employment_duration",
    "loan_intent",
    "loan_grade",
    "loan_amnt",
    "loan_int_rate",
    "term_years",
    "historical_default",
    "cred_hist_length",
]

NUMERIC_FEATURES: List[str] = [
    "customer_age",
    "customer_income",
    "employment_duration",
    "loan_amnt",
    "loan_int_rate",
    "term_years",
    "cred_hist_length",
]

CATEGORICAL_FEATURES: List[str] = [
    "home_ownership",
    "loan_intent",
    "loan_grade",
    "historical_default",
]

# Positive class is the "good" outcome ("NO DEFAULT" -> 1).
POSITIVE_LABEL = "NO DEFAULT"


# ----------------------------------------------------------------------
# Data loading
# ----------------------------------------------------------------------
def _load_dataset() -> pd.DataFrame:
    """
    Load the loan dataset, preferring the cleaned version when it exists.

    Returns
    -------
    pd.DataFrame
        The loaded, unstructured dataset.

    Raises
    ------
    FileNotFoundError
        If neither the cleaned nor the raw dataset can be located.
    """
    candidate_paths: List[str] = [CLEANED_CSV, RAW_CSV]

    for path in candidate_paths:
        if os.path.exists(path):
            print(f"[OK] Loading dataset from: {path}")
            return pd.read_csv(path)

    available = [p for p in candidate_paths if os.path.exists(p)] or "no dataset found"
    raise FileNotFoundError(
        f"Dataset not found. Looked for: {RAW_CSV} and {CLEANED_CSV}. "
        f"Found: {available}"
    )


def _prepare_data(
    df: pd.DataFrame,
) -> Tuple[pd.DataFrame, np.ndarray, LabelEncoder]:
    """
    Validate columns, build the feature matrix and encode the target.

    Parameters
    ----------
    df : pd.DataFrame
        Raw or cleaned loan dataset.

    Returns
    -------
    Tuple[pd.DataFrame, np.ndarray, LabelEncoder]
        Features, encoded target array, and the fitted label encoder.

    Raises
    ------
    ValueError
        If required columns are missing or the target has one class only.
    """
    missing_features = [c for c in FEATURE_COLUMNS if c not in df.columns]
    if missing_features:
        raise ValueError(
            "Missing feature columns: "
            f"{missing_features}. Available: {list(df.columns)}"
        )

    if TARGET_COLUMN not in df.columns:
        raise ValueError(
            f"Target column '{TARGET_COLUMN}' not found in the dataset."
        )

    df = df.dropna(subset=[TARGET_COLUMN]).copy()

    if df[TARGET_COLUMN].nunique() < 2:
        raise ValueError(
            "Target column must contain at least two classes for "
            "classification."
        )

    X: pd.DataFrame = df[FEATURE_COLUMNS].copy()
    y: np.ndarray = df[TARGET_COLUMN].values

    label_encoder = LabelEncoder()
    y_encoded: np.ndarray = label_encoder.fit_transform(y)

    return X, y_encoded, label_encoder


# ----------------------------------------------------------------------
# Pipeline construction
# ----------------------------------------------------------------------
def _build_pipeline() -> Pipeline:
    """
    Build the preprocessing + Random Forest pipeline.

    Numeric features are median-imputed and standardised; categorical
    features are filled with the most frequent value and one-hot encoded.

    Returns
    -------
    Pipeline
        A scikit-learn pipeline ready to be fitted.
    """
    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, NUMERIC_FEATURES),
            ("cat", categorical_transformer, CATEGORICAL_FEATURES),
        ],
        remainder="drop",
    )

    classifier = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        random_state=42,
        n_jobs=-1,
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", classifier),
        ]
    )

    return pipeline


# ----------------------------------------------------------------------
# Training entry point
# ----------------------------------------------------------------------
def train_model(
    test_size: float = 0.2,
    random_state: int = 42,
    save: bool = True,
) -> Dict[str, Any]:
    """
    Train a loan prediction model and report evaluation metrics.

    Parameters
    ----------
    test_size : float
        Proportion of the dataset used for the test split.
    random_state : int
        Random seed for reproducibility.
    save : bool
        Whether to persist the fitted pipeline to disk.

    Returns
    -------
    Dict[str, Any]
        A dictionary containing the trained pipeline, label encoder,
        feature columns, metrics, and the path where the model was saved.
    """
    print("\n" + "=" * 60)
    print("         LOAN PREDICTION MODEL TRAINING")
    print("=" * 60)

    df = _load_dataset()
    X, y, label_encoder = _prepare_data(df)

    print(f"\n[INFO] Dataset shape: {df.shape}")
    print(f"Features: {len(FEATURE_COLUMNS)} | Target: {TARGET_COLUMN}")
    print("Target distribution:")
    print(df[TARGET_COLUMN].value_counts().to_string())

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )

    print(f"\nTraining set: {X_train.shape[0]} rows")
    print(f"Test set:     {X_test.shape[0]} rows")

    pipeline = _build_pipeline()

    print("\n[INFO] Training Random Forest Classifier...")
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)

    # ------------------------------------------------------------------
    # Metrics
    # ------------------------------------------------------------------
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, pos_label=1, zero_division=0)
    recall = recall_score(y_test, y_pred, pos_label=1, zero_division=0)
    f1 = f1_score(y_test, y_pred, pos_label=1, zero_division=0)
    cm = confusion_matrix(y_test, y_pred)

    classes = label_encoder.classes_.tolist()
    labels = [str(c) for c in classes]

    print("\n" + "=" * 60)
    print("        MODEL PERFORMANCE")
    print("=" * 60)
    print(f"\nAccuracy : {accuracy:.4f} ({accuracy * 100:.2f}%)")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1 Score : {f1:.4f}")

    print("\nConfusion Matrix (rows=actual, cols=predicted):")
    print(pd.DataFrame(cm, index=labels, columns=labels).to_string())

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=labels))

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------
    model_path: Optional[str] = None
    if save:
        os.makedirs(MODELS_DIR, exist_ok=True)
        artifact: Dict[str, Any] = {
            "pipeline": pipeline,
            "label_encoder": label_encoder,
            "feature_columns": FEATURE_COLUMNS,
            "positive_label": POSITIVE_LABEL,
            "metrics": {
                "accuracy": accuracy,
                "precision": precision,
                "recall": recall,
                "f1": f1,
                "confusion_matrix": cm.tolist(),
                "classes": classes,
            },
        }
        joblib.dump(artifact, MODEL_PATH)
        model_path = MODEL_PATH
        print(f"\n[OK] Model saved to: {MODEL_PATH}")

    return {
        "pipeline": pipeline,
        "label_encoder": label_encoder,
        "feature_columns": FEATURE_COLUMNS,
        "metrics": {
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "confusion_matrix": cm,
            "classes": classes,
        },
        "model_path": model_path,
    }


if __name__ == "__main__":
    train_model()
