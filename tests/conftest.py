"""
Shared pytest fixtures for the LoanLens AI test suite.

Fixtures build small, deterministic synthetic datasets that mirror the
schema of the real ``bank_loan.csv`` so tests never depend on the
presence of the production data file.
"""

from __future__ import annotations

import os

import pandas as pd
import pytest

# ----------------------------------------------------------------------
# Synthetic dataset builder
# ----------------------------------------------------------------------
REQUIRED_COLUMNS = [
    "customer_id",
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
    "Current_loan_status",
]


@pytest.fixture
def sample_df() -> pd.DataFrame:
    """
    Build a small, realistic loan dataset for unit tests.

    Returns
    -------
    pandas.DataFrame
        A 12-row dataframe with all required columns and a mix of
        ``NO DEFAULT`` / ``DEFAULT`` outcomes.
    """
    data = {
        "customer_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        "customer_age": [22, 21, 45, 33, 51, 28, 39, 44, 30, 26, 55, 37],
        "customer_income": [
            59000, 9600, 81000, 52000, 120000, 33000, 47000, 64000,
            38000, 41000, 99000, 46000,
        ],
        "home_ownership": [
            "RENT", "OWN", "MORTGAGE", "RENT", "OWN", "RENT",
            "MORTGAGE", "OWN", "RENT", "RENT", "OWN", "MORTGAGE",
        ],
        "employment_duration": [
            123.0, 5.0, 240.0, 60.0, 300.0, 12.0, 150.0, 180.0,
            24.0, 36.0, 260.0, 90.0,
        ],
        "loan_intent": [
            "PERSONAL", "EDUCATION", "MEDICAL", "VENTURE", "DEBT", "HOME",
            "PERSONAL", "EDUCATION", "MEDICAL", "VENTURE", "HOME", "DEBT",
        ],
        "loan_grade": ["C", "A", "A", "B", "A", "D", "B", "A", "C", "B", "A", "B"],
        "loan_amnt": [
            35000, 1000, 25000, 8000, 50000, 15000, 12000, 18000,
            9000, 14000, 30000, 11000,
        ],
        "loan_int_rate": [
            16.02, 11.14, 8.90, 13.50, 7.20, 18.75, 12.40, 9.80,
            15.10, 14.00, 7.80, 12.00,
        ],
        "term_years": [10, 1, 5, 5, 10, 5, 5, 10, 5, 5, 10, 5],
        "historical_default": [
            "Y", None, "N", "N", "N", "Y", "N", "N", "Y", "N", "N", "N",
        ],
        "cred_hist_length": [3, 2, 15, 8, 20, 4, 9, 12, 5, 6, 18, 7],
        "Current_loan_status": [
            "DEFAULT", "NO DEFAULT", "NO DEFAULT", "NO DEFAULT", "NO DEFAULT",
            "DEFAULT", "NO DEFAULT", "NO DEFAULT", "DEFAULT", "NO DEFAULT",
            "NO DEFAULT", "NO DEFAULT",
        ],
    }
    return pd.DataFrame(data)


@pytest.fixture
def sample_df_path(tmp_path, sample_df) -> str:
    """
    Write the synthetic dataset to a temporary CSV file.

    Parameters
    ----------
    tmp_path : pathlib.Path
        pytest-provided temporary directory.

    Returns
    -------
    str
        Path to the written CSV file.
    """
    path = tmp_path / "bank_loan.csv"
    sample_df.to_csv(path, index=False)
    return str(path)


@pytest.fixture
def minimal_catalog_df() -> pd.DataFrame:
    """
    Build a tiny dataframe with only the columns the KPI / insight
    functions require, so defensive-missing-column tests can target
    a specific absence.
    """
    return pd.DataFrame(
        {
            "customer_id": [1, 2, 3],
            "loan_amnt": [1000, 2000, 3000],
            "customer_income": [10000, 20000, 30000],
            "loan_int_rate": [5.0, 6.0, 7.0],
            "loan_intent": ["PERSONAL", "EDUCATION", "MEDICAL"],
            "loan_grade": ["A", "B", "C"],
            "Current_loan_status": ["NO DEFAULT", "DEFAULT", "NO DEFAULT"],
        }
    )
