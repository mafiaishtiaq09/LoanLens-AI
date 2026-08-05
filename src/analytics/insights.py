"""
Automatic business insights for LoanLens AI.

This module derives a set of human-readable, business-relevant insights
from the cleaned loan dataset. Every function is defensive: it returns
a neutral value when a required column is missing instead of raising.
"""

from __future__ import annotations

from typing import Any, Dict, List

import pandas as pd

from src.utils.config import TARGET_COLUMN

APPROVED_STATUS = "NO DEFAULT"


def _require(df: pd.DataFrame, column: str) -> bool:
    """Return True if ``column`` exists in ``df``."""
    return column in df.columns


def highest_funded_purpose(df: pd.DataFrame) -> str:
    """
    Return the loan purpose with the highest total funded amount.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    str
        A human-readable sentence describing the top purpose.
    """
    if not _require(df, "loan_intent") or not _require(df, "loan_amnt"):
        return "Loan purpose data is not available."

    grouped = df.groupby("loan_intent")["loan_amnt"].sum().sort_values(ascending=False)
    if grouped.empty:
        return "No loan purpose data available."

    top_purpose = grouped.index[0]
    top_amount = grouped.iloc[0]
    return (
        f"**{top_purpose}** is the highest funded purpose with "
        f"**£{top_amount:,.0f}** in total loans."
    )


def highest_approval_category(df: pd.DataFrame) -> str:
    """
    Return the category with the highest count of approved loans.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    str
        A human-readable sentence describing the top category.
    """
    if not _require(df, "loan_intent") or not _require(df, TARGET_COLUMN):
        return "Approval category data is not available."

    approved = df[df[TARGET_COLUMN] == APPROVED_STATUS]
    if approved.empty:
        return "No approved loans found."

    top_category = approved["loan_intent"].mode()[0]
    count = int((approved["loan_intent"] == top_category).sum())
    return (
        f"**{top_category}** loans have the highest approval count with "
        f"**{count:,}** approved applications."
    )


def average_loan_amount(df: pd.DataFrame) -> str:
    """
    Return the average loan amount.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    str
        A human-readable sentence describing the average loan amount.
    """
    if not _require(df, "loan_amnt"):
        return "Loan amount data is not available."

    avg = df["loan_amnt"].mean()
    return f"The average loan amount is **£{avg:,.0f}**."


def highest_interest_segment(df: pd.DataFrame) -> str:
    """
    Return the loan grade with the highest average interest rate.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    str
        A human-readable sentence describing the top interest segment.
    """
    if not _require(df, "loan_grade") or not _require(df, "loan_int_rate"):
        return "Interest rate data is not available."

    grouped = df.groupby("loan_grade")["loan_int_rate"].mean().sort_values(ascending=False)
    if grouped.empty:
        return "No interest data available."

    top_grade = grouped.index[0]
    top_rate = grouped.iloc[0]
    return (
        f"Grade **{top_grade}** carries the highest average interest rate "
        f"at **{top_rate:.2f}%**."
    )


def best_performing_grade(df: pd.DataFrame) -> str:
    """
    Return the loan grade with the highest approval rate.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    str
        A human-readable sentence describing the best-performing grade.
    """
    if not _require(df, "loan_grade") or not _require(df, TARGET_COLUMN):
        return "Grade approval data is not available."

    grouped = (
        df.groupby("loan_grade")[TARGET_COLUMN]
        .apply(lambda s: (s == APPROVED_STATUS).mean())
        .sort_values(ascending=False)
    )
    if grouped.empty:
        return "No grade data available."

    top_grade = grouped.index[0]
    top_rate = grouped.iloc[0]
    return (
        f"Grade **{top_grade}** is the best-performing segment with an "
        f"approval rate of **{top_rate * 100:.1f}%**."
    )


def generate_all_insights(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Generate all business insights.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    list of dict
        A list of ``{"title": str, "text": str}`` entries ready for
        display inside Streamlit containers.
    """
    return [
        {
            "title": "Highest Funded Purpose",
            "text": highest_funded_purpose(df),
        },
        {
            "title": "Highest Approval Category",
            "text": highest_approval_category(df),
        },
        {
            "title": "Average Loan Amount",
            "text": average_loan_amount(df),
        },
        {
            "title": "Highest Interest Segment",
            "text": highest_interest_segment(df),
        },
        {
            "title": "Best-Performing Grade",
            "text": best_performing_grade(df),
        },
    ]
