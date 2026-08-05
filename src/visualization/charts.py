"""
Responsive Plotly chart builders for LoanLens AI.

Every function in this module accepts a cleaned pandas DataFrame and
returns a ``plotly.graph_objects.Figure``. The charts are intentionally
responsive and use a minimal, consistent colour palette.

Each function is defensive: if a required column is missing it returns
``None`` rather than raising, so the dashboard can skip gracefully.
"""

from __future__ import annotations

from typing import Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.utils.config import TARGET_COLUMN

# ----------------------------------------------------------------------
# Minimal colour palette
# ----------------------------------------------------------------------
PALETTE = [
    "#1F77B4",
    "#FF7F0E",
    "#2CA02C",
    "#D62728",
    "#9467BD",
    "#8C564B",
    "#E377C2",
    "#7F7F7F",
    "#BCBD22",
    "#17BECF",
]

APPROVED_COLOR = "#2CA02C"
DEFAULT_COLOR = "#D62728"


def _require(df: pd.DataFrame, column: str) -> bool:
    """Return True if ``column`` exists in ``df``."""
    return column in df.columns


def _style(fig: go.Figure, title: str) -> go.Figure:
    """Apply consistent, minimal styling to a figure."""
    fig.update_layout(
        title=title,
        template="plotly_white",
        margin=dict(l=20, r=20, t=50, b=20),
        height=400,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig


def loan_status_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """Distribution of current loan status."""
    if not _require(df, TARGET_COLUMN):
        return None

    counts = df[TARGET_COLUMN].value_counts().reset_index()
    counts.columns = ["status", "count"]

    fig = px.bar(
        counts,
        x="status",
        y="count",
        color="status",
        color_discrete_map={
            "NO DEFAULT": APPROVED_COLOR,
            "DEFAULT": DEFAULT_COLOR,
        },
        text="count",
        labels={"status": "Loan Status", "count": "Number of Loans"},
    )
    fig.update_traces(textposition="outside")
    return _style(fig, "Loan Status Distribution")


def purpose_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """Distribution of loan purposes."""
    if not _require(df, "loan_intent"):
        return None

    counts = df["loan_intent"].value_counts().reset_index()
    counts.columns = ["purpose", "count"]

    fig = px.bar(
        counts,
        x="purpose",
        y="count",
        color="purpose",
        color_discrete_sequence=PALETTE,
        labels={"purpose": "Loan Purpose", "count": "Number of Loans"},
    )
    return _style(fig, "Loan Purpose Distribution")


def home_ownership_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """Distribution of home ownership types."""
    if not _require(df, "home_ownership"):
        return None

    counts = df["home_ownership"].value_counts().reset_index()
    counts.columns = ["ownership", "count"]

    fig = px.pie(
        counts,
        names="ownership",
        values="count",
        color_discrete_sequence=PALETTE,
        hole=0.35,
    )
    fig.update_traces(textinfo="percent+label")
    return _style(fig, "Home Ownership Distribution")


def grade_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """Distribution of loan grades."""
    if not _require(df, "loan_grade"):
        return None

    counts = df["loan_grade"].value_counts().reset_index()
    counts.columns = ["grade", "count"]

    fig = px.bar(
        counts,
        x="grade",
        y="count",
        color="grade",
        color_discrete_sequence=PALETTE,
        labels={"grade": "Loan Grade", "count": "Number of Loans"},
    )
    return _style(fig, "Grade Distribution")


def top_states_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """
    Top states by total loan amount.

    Returns ``None`` if the dataset has no state column, so the
    dashboard can skip this chart gracefully.
    """
    state_col = None
    for candidate in ("state", "address_state", "region"):
        if _require(df, candidate):
            state_col = candidate
            break

    if state_col is None or not _require(df, "loan_amnt"):
        return None

    grouped = df.groupby(state_col)["loan_amnt"].sum().nlargest(10).reset_index()

    fig = px.bar(
        grouped,
        x="loan_amnt",
        y=state_col,
        orientation="h",
        color="loan_amnt",
        color_continuous_scale="Blues",
        labels={"loan_amnt": "Total Loan Amount", state_col: "State"},
    )
    fig.update_layout(coloraxis_showscale=False)
    return _style(fig, "Top 10 States by Loan Amount")


def monthly_trend(df: pd.DataFrame) -> Optional[go.Figure]:
    """
    Monthly loan trend.

    Returns ``None`` if the dataset has no issue-date column, so the
    dashboard can skip this chart gracefully.
    """
    date_col = None
    for candidate in ("issue_date", "issue_d", "date"):
        if _require(df, candidate):
            date_col = candidate
            break

    if date_col is None or not _require(df, "loan_amnt"):
        return None

    work = df.copy()
    work[date_col] = pd.to_datetime(work[date_col], errors="coerce")
    work = work.dropna(subset=[date_col])
    work["month"] = work[date_col].dt.to_period("M").astype(str)

    monthly = work.groupby("month")["loan_amnt"].sum().reset_index()

    fig = px.line(
        monthly,
        x="month",
        y="loan_amnt",
        markers=True,
        labels={"month": "Month", "loan_amnt": "Loan Amount"},
    )
    return _style(fig, "Monthly Loan Trend")


def interest_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """Distribution of interest rates."""
    if not _require(df, "loan_int_rate"):
        return None

    fig = px.histogram(
        df,
        x="loan_int_rate",
        nbins=30,
        color_discrete_sequence=PALETTE,
        labels={"loan_int_rate": "Interest Rate (%)"},
    )
    fig.update_layout(bargap=0.05)
    fig.update_xaxes(title_text="Interest Rate (%)")
    fig.update_yaxes(title_text="Number of Loans")
    return _style(fig, "Interest Rate Distribution")


def dti_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """
    Distribution of the debt-to-income ratio (approximated).

    DTI is estimated as ``loan_amnt / customer_income`` because the
    raw dataset does not expose a dedicated DTI column.
    """
    if not _require(df, "loan_amnt") or not _require(df, "customer_income"):
        return None

    income = df["customer_income"].replace(0, pd.NA)
    dti = df["loan_amnt"] / income
    dti = dti.replace([float("inf"), float("-inf")], pd.NA).dropna()

    fig = px.histogram(
        dti,
        nbins=30,
        color_discrete_sequence=PALETTE,
        labels={"value": "Debt-to-Income Ratio"},
    )
    fig.update_layout(bargap=0.05)
    fig.update_xaxes(title_text="Debt-to-Income Ratio")
    fig.update_yaxes(title_text="Number of Loans")
    return _style(fig, "DTI Distribution")


def loan_amount_chart(df: pd.DataFrame) -> Optional[go.Figure]:
    """Histogram of loan amounts."""
    if not _require(df, "loan_amnt"):
        return None

    fig = px.histogram(
        df,
        x="loan_amnt",
        nbins=30,
        color_discrete_sequence=PALETTE,
        labels={"loan_amnt": "Loan Amount (£)"},
    )
    fig.update_layout(bargap=0.05)
    fig.update_xaxes(title_text="Loan Amount (£)")
    fig.update_yaxes(title_text="Number of Loans")
    return _style(fig, "Loan Amount Distribution")


def correlation_heatmap(df: pd.DataFrame) -> Optional[go.Figure]:
    """
    Correlation heatmap of numeric columns.

    Returns ``None`` if no numeric columns are available.
    """
    numeric = df.select_dtypes(include=["int64", "float64"])
    if numeric.shape[1] < 2:
        return None

    corr = numeric.corr()

    fig = go.Figure(
        data=go.Heatmap(
            z=corr.values,
            x=corr.columns,
            y=corr.columns,
            colorscale="Blues",
            zmin=-1,
            zmax=1,
            text=corr.round(2).values,
            texttemplate="%{text}",
            colorbar=dict(title="Correlation"),
        )
    )
    fig.update_layout(
        height=520,
        margin=dict(l=20, r=20, t=50, b=20),
        title="Numeric Correlation Heatmap",
    )
    return fig


def build_all_charts(df: pd.DataFrame) -> dict:
    """
    Build every chart, skipping missing columns.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned loan dataset.

    Returns
    -------
    dict
        Mapping of chart name to figure (or ``None`` when skipped).
    """
    return {
        "loan_status": loan_status_chart(df),
        "purpose": purpose_chart(df),
        "home_ownership": home_ownership_chart(df),
        "grade": grade_chart(df),
        "top_states": top_states_chart(df),
        "monthly_trend": monthly_trend(df),
        "interest": interest_chart(df),
        "dti": dti_chart(df),
        "loan_amount": loan_amount_chart(df),
        "correlation": correlation_heatmap(df),
    }
