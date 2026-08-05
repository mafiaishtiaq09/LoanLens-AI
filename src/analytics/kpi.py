"""
KPI (Key Performance Indicator) calculation functions for LoanLens AI.

Each function is a pure, reusable helper that accepts a cleaned
pandas DataFrame and returns a single, well-typed metric value.

The functions are designed to be defensive: they never crash when a
column is missing and gracefully fall back to a neutral value.
"""

from __future__ import annotations

import pandas as pd

from src.utils.config import TARGET_COLUMN

# ----------------------------------------------------------------------
# Status constants
# ----------------------------------------------------------------------
APPROVED_STATUS = "NO DEFAULT"


def _require(df: pd.DataFrame, column: str) -> bool:
    """Return True if ``column`` exists in ``df``."""
    return column in df.columns


def calculate_total_loans(df: pd.DataFrame) -> int:
    """
    Return the total number of loan applications.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    int
        Total row count.
    """
    return int(df.shape[0])


def calculate_total_funded(df: pd.DataFrame, column: str = "loan_amnt") -> float:
    """
    Return the total funded loan amount.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.
    column : str
        Column that holds the funded loan amount.

    Returns
    -------
    float
        Sum of all funded loan amounts.
    """
    if not _require(df, column):
        return 0.0
    return float(df[column].sum())


def calculate_total_received(df: pd.DataFrame, column: str = "loan_amnt") -> float:
    """
    Return the total loan amount recovered from non-default loans.

    This is a reasonable proxy for "received" given the available
    dataset, which does not expose a dedicated received-amount column.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.
    column : str
        Column that holds the funded loan amount.

    Returns
    -------
    float
        Sum of funded amounts for non-default loans.
    """
    if not _require(df, column) or not _require(df, TARGET_COLUMN):
        return 0.0
    recovered = df.loc[df[TARGET_COLUMN] == APPROVED_STATUS, column]
    return float(recovered.sum())


def calculate_average_interest(df: pd.DataFrame, column: str = "loan_int_rate") -> float:
    """
    Return the average interest rate.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.
    column : str
        Column holding the interest rate.

    Returns
    -------
    float
        Mean interest rate.
    """
    if not _require(df, column):
        return 0.0
    return float(df[column].mean())


def calculate_average_dti(df: pd.DataFrame) -> float:
    """
    Return the average debt-to-income ratio (approximated).

    The raw dataset does not contain a DTI column, so DTI is
    approximated as ``loan_amnt / customer_income``. Infinite values
    are capped and missing ratios are treated as zero.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    float
        Average DTI ratio.
    """
    if not _require(df, "loan_amnt") or not _require(df, "customer_income"):
        return 0.0

    income = df["customer_income"].replace(0, pd.NA)
    dti = df["loan_amnt"] / income
    dti = dti.replace([float("inf"), float("-inf")], pd.NA).fillna(0.0)

    return float(dti.mean())


def calculate_approval_rate(df: pd.DataFrame) -> float:
    """
    Return the loan approval rate (fraction of non-default loans).

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    float
        Approval rate as a fraction between 0 and 1.
    """
    total = df.shape[0]
    if total == 0 or not _require(df, TARGET_COLUMN):
        return 0.0
    approved = int((df[TARGET_COLUMN] == APPROVED_STATUS).sum())
    return approved / total


def compute_all_kpis(df: pd.DataFrame) -> dict:
    """
    Compute the full set of dashboard KPIs.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    dict
        Mapping of KPI name to its value.
    """
    return {
        "total_loans": calculate_total_loans(df),
        "total_funded": calculate_total_funded(df),
        "total_received": calculate_total_received(df),
        "average_interest": calculate_average_interest(df),
        "average_dti": calculate_average_dti(df),
        "approval_rate": calculate_approval_rate(df),
    }


def format_kpi(value: float, kind: str = "number") -> str:
    """
    Format a KPI value for display in the dashboard.

    Parameters
    ----------
    value : float
        Raw KPI value.
    kind : str
        One of ``"number"``, ``"currency"``, ``"percent"``, or
        ``"rate"``.

    Returns
    -------
    str
        Formatted string.
    """
    if kind == "currency":
        return f"£{value:,.0f}"
    if kind == "percent":
        return f"{value:.2f}%"
    if kind == "rate":
        return f"{value * 100:.1f}%"
    return f"{value:,.0f}"
