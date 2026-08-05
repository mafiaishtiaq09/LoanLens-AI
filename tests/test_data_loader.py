"""
Unit tests for ``src.data.data_loader``.

Covers successful loading, missing-file handling, and correct
propagation of ``pandas.read_csv`` keyword arguments.
"""

from __future__ import annotations

import os

import pandas as pd
import pytest

from src.data.data_loader import load_dataset, load_clean_dataset


class TestLoadDataset:
    """Tests for the primary ``load_dataset`` function."""

    def test_returns_dataframe(self, sample_df_path):
        """Loading an existing file returns a pandas DataFrame."""
        df = load_dataset(
            file_name=os.path.basename(sample_df_path),
            data_dir=os.path.dirname(sample_df_path),
        )
        assert isinstance(df, pd.DataFrame)
        assert not df.empty

    def test_loads_correct_rows(self, sample_df_path):
        """The loaded dataframe matches the source record count."""
        df = load_dataset(
            file_name=os.path.basename(sample_df_path),
            data_dir=os.path.dirname(sample_df_path),
        )
        assert len(df) == 12

    def test_returns_none_when_file_missing(self, tmp_path):
        """A missing file returns None rather than raising."""
        result = load_dataset("does_not_exist.csv", data_dir=str(tmp_path))
        assert result is None

    def test_none_when_directory_missing(self, tmp_path):
        """A non-existent directory also returns None."""
        result = load_dataset("bank_loan.csv", data_dir=str(tmp_path / "nope"))
        assert result is None

    def test_passes_read_csv_kwargs(self, tmp_path):
        """Extra keyword arguments are forwarded to pandas.read_csv."""
        path = tmp_path / "data.csv"
        pd.DataFrame({"a": [1, 2, 3]}).to_csv(path, index=False)

        df = load_dataset(
            file_name=path.name,
            data_dir=str(tmp_path),
            usecols=["a"],
        )
        assert list(df.columns) == ["a"]


class TestLoadCleanDataset:
    """Tests for the ``load_clean_dataset`` helper."""

    def test_returns_dataframe(self, sample_df_path):
        """Loading an existing cleaned file returns a DataFrame."""
        df = load_clean_dataset(
            file_name=os.path.basename(sample_df_path),
            data_dir=os.path.dirname(sample_df_path),
        )
        assert isinstance(df, pd.DataFrame)

    def test_returns_none_when_missing(self, tmp_path):
        """A missing cleaned file returns None."""
        result = load_clean_dataset(
            file_name="missing.csv",
            data_dir=str(tmp_path),
        )
        assert result is None

    def test_defaults_to_processed_dir(self, monkeypatch, sample_df_path):
        """
        When ``data_dir`` is None the function falls back to the
        configured processed directory.
        """
        import src.data.data_loader as loader_module
        from src.utils import config

        temp_dir = os.path.dirname(sample_df_path)
        monkeypatch.setattr(config, "PROCESSED_DATA_DIR", temp_dir)

        # Write the file under the expected default filename.
        default_name = "cleaned_bank_loan.csv"
        target = os.path.join(temp_dir, default_name)
        pd.read_csv(sample_df_path).to_csv(target, index=False)

        df = load_clean_dataset(file_name=default_name)
        assert isinstance(df, pd.DataFrame)
        assert not df.empty
