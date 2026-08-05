"""
Unit tests for ``src.prediction`` (training + inference).

These tests use a small synthetic dataset and monkeypatch the module
constants so that no production data, model, or artifacts are touched.
"""

from __future__ import annotations

import os

import joblib
import numpy as np
import pandas as pd
import pytest

import src.prediction.train_model as train_module
import src.prediction.predict as predict_module


# ----------------------------------------------------------------------
# Fixtures
# ----------------------------------------------------------------------
@pytest.fixture
def trained_model_path(tmp_path, sample_df):
    """
    Train a lightweight Random Forest on the synthetic dataset and
    return the path to the saved artifact.

    The model is trained on a small split so the test runs fast.
    """
    # Point the training module at the in-memory dataset and a temp output.
    original_load = train_module._load_dataset

    def fake_load():
        return sample_df.copy()

    train_module._load_dataset = fake_load

    original_model_path = train_module.MODEL_PATH
    train_module.MODEL_PATH = str(tmp_path / "loan_prediction.pkl")

    try:
        result = train_module.train_model(
            test_size=0.4,
            random_state=42,
            save=True,
        )
    finally:
        train_module._load_dataset = original_load
        train_module.MODEL_PATH = original_model_path

    assert os.path.exists(train_module.MODEL_PATH)
    return train_module.MODEL_PATH


# ----------------------------------------------------------------------
# train_model tests
# ----------------------------------------------------------------------
class TestTrainModel:
    def test_train_returns_expected_keys(self, tmp_path, sample_df):
        """``train_model`` returns a dict with the documented keys."""
        original_load = train_module._load_dataset
        train_module._load_dataset = lambda: sample_df.copy()
        original_model_path = train_module.MODEL_PATH
        train_module.MODEL_PATH = str(tmp_path / "model.pkl")

        try:
            result = train_module.train_model(test_size=0.4, save=False)
        finally:
            train_module._load_dataset = original_load
            train_module.MODEL_PATH = original_model_path

        assert isinstance(result, dict)
        assert "pipeline" in result
        assert "label_encoder" in result
        assert "feature_columns" in result
        assert "metrics" in result
        assert "model_path" in result

    def test_metrics_present(self, tmp_path, sample_df):
        """Training produces accuracy and F1 metrics."""
        original_load = train_module._load_dataset
        train_module._load_dataset = lambda: sample_df.copy()
        original_model_path = train_module.MODEL_PATH
        train_module.MODEL_PATH = str(tmp_path / "model.pkl")

        try:
            result = train_module.train_model(test_size=0.4, save=False)
        finally:
            train_module._load_dataset = original_load
            train_module.MODEL_PATH = original_model_path

        metrics = result["metrics"]
        for key in ("accuracy", "precision", "recall", "f1", "classes"):
            assert key in metrics

    def test_save_creates_file(self, tmp_path, sample_df):
        """Setting ``save=True`` persists the artifact to disk."""
        original_load = train_module._load_dataset
        train_module._load_dataset = lambda: sample_df.copy()
        model_path = str(tmp_path / "saved_model.pkl")
        original_model_path = train_module.MODEL_PATH
        train_module.MODEL_PATH = model_path

        try:
            train_module.train_model(test_size=0.4, save=True)
        finally:
            train_module._load_dataset = original_load
            train_module.MODEL_PATH = original_model_path

        assert os.path.exists(model_path)
        artifact = joblib.load(model_path)
        assert "pipeline" in artifact
        assert "label_encoder" in artifact

    def test_missing_dataset_raises(self):
        """A missing dataset raises FileNotFoundError."""
        original_load = train_module._load_dataset
        train_module._load_dataset = lambda: (_ for _ in ()).throw(
            FileNotFoundError("missing")
        )

        try:
            with pytest.raises(FileNotFoundError):
                train_module.train_model(save=False)
        finally:
            train_module._load_dataset = original_load

    def test_prepare_data_raises_on_missing_target(self, sample_df):
        """A dataframe without the target column raises ValueError."""
        bad_df = sample_df.drop(columns=["Current_loan_status"])
        with pytest.raises(ValueError):
            train_module._prepare_data(bad_df)


# ----------------------------------------------------------------------
# predict_loan tests
# ----------------------------------------------------------------------
class TestPredictLoan:
    def _artifact_via_train(self, tmp_path, sample_df):
        """Train a model and return its path."""
        original_load = train_module._load_dataset
        train_module._load_dataset = lambda: sample_df.copy()
        model_path = str(tmp_path / "pred_model.pkl")
        original_model_path = train_module.MODEL_PATH
        train_module.MODEL_PATH = model_path

        try:
            train_module.train_model(test_size=0.4, save=True)
        finally:
            train_module._load_dataset = original_load
            train_module.MODEL_PATH = original_model_path

        return model_path

    def test_single_record_prediction(self, tmp_path, sample_df):
        """A single dict input returns a scalar prediction and label."""
        model_path = self._artifact_via_train(tmp_path, sample_df)

        record = sample_df.iloc[0].to_dict()
        result = predict_module.predict_loan(record, model_path=model_path)

        assert isinstance(result["prediction"], int)
        assert isinstance(result["label"], str)
        assert "classes" in result
        assert "probabilities" in result

    def test_dataframe_prediction(self, tmp_path, sample_df):
        """A DataFrame input returns list predictions."""
        model_path = self._artifact_via_train(tmp_path, sample_df)

        result = predict_module.predict_loan(sample_df, model_path=model_path)

        assert isinstance(result["prediction"], list)
        assert len(result["prediction"]) == len(sample_df)
        assert isinstance(result["label"], list)

    def test_missing_model_raises(self, tmp_path):
        """A missing artifact raises FileNotFoundError."""
        with pytest.raises(FileNotFoundError):
            predict_module.predict_loan(
                {"customer_age": 30},
                model_path=str(tmp_path / "nope.pkl"),
            )

    def test_missing_columns_raises(self, tmp_path, sample_df):
        """Missing required feature columns raise ValueError."""
        model_path = self._artifact_via_train(tmp_path, sample_df)

        bad = sample_df.drop(columns=["loan_amnt"]).iloc[0].to_dict()
        with pytest.raises(ValueError):
            predict_module.predict_loan(bad, model_path=model_path)

    def test_empty_input_raises(self, tmp_path, sample_df):
        """Empty input raises ValueError."""
        model_path = self._artifact_via_train(tmp_path, sample_df)

        with pytest.raises(ValueError):
            predict_module.predict_loan([], model_path=model_path)

    def test_load_model_helper(self, tmp_path, sample_df):
        """``load_model`` returns the artifact dictionary."""
        model_path = self._artifact_via_train(tmp_path, sample_df)
        artifact = predict_module.load_model(model_path=model_path)
        assert "pipeline" in artifact
        assert "label_encoder" in artifact
