"""
LoanLens AI - Bank Loan Analytics Dashboard.

A production-quality Streamlit application that loads, cleans, filters,
and visualises a bank loan dataset. The dashboard presents professional
KPI cards, responsive Plotly charts, and automatic business insights.

Architecture
------------
- ``src/analytics/kpi.py``         -> metric calculations
- ``src/analytics/insights.py``    -> automatic business insights
- ``src/visualization/charts.py``  -> responsive Plotly chart builders
- ``src/data/data_cleaner.py``     -> cleaning pipeline
- ``src/data/data_loader.py``      -> raw dataset loading
"""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from src.utils.config import APP_TITLE, APP_SUBTITLE, APP_ICON
from src.data.data_loader import load_dataset
from src.data.data_cleaner import DataCleaner
from src.analytics.kpi import (
    compute_all_kpis,
    format_kpi,
)
from src.analytics.insights import generate_all_insights
from src.visualization.charts import build_all_charts
from src.reports.pdf_report import generate_pdf_report
from src.reports.excel_export import ExcelExporter

# ----------------------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------------------
st.set_page_config(
    page_title=f"{APP_TITLE} - {APP_SUBTITLE}",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------
# Data loading (cached)
# ----------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def get_clean_data() -> tuple:
    """
    Load, clean, and return the loan dataset.

    Returns
    -------
    tuple
        ``(raw_df, clean_df)`` or ``(None, None)`` when the dataset
        could not be loaded.
    """
    raw = load_dataset()
    if raw is None:
        return None, None

    cleaner = DataCleaner(raw)
    clean = cleaner.clean(save=False)
    return raw, clean


raw_df, clean_df = get_clean_data()

# ----------------------------------------------------------------------
# Sidebar
# ----------------------------------------------------------------------
with st.sidebar:
    st.title(f"{APP_ICON} {APP_TITLE}")
    st.caption(APP_SUBTITLE)

    # --- Live Demo Link -------------------------------------------
    st.markdown(
        "#### 🌐 Live Demo\n"
        "[https://loanlens-ai-hahu8et9mwftjuknzmyxaq.streamlit.app]"
        "(https://loanlens-ai-hahu8et9mwftjuknzmyxaq.streamlit.app)"
    )

    st.markdown("---")

    if clean_df is None:
        st.error("❌ Dataset not found. Please ensure `data/raw/bank_loan.csv` exists.")
        st.stop()

    # --- Dataset Information -------------------------------------
    st.markdown("### Dataset Information")
    st.write(f"**Rows:** {clean_df.shape[0]:,}")
    st.write(f"**Columns:** {clean_df.shape[1]}")

    with st.expander("View Columns"):
        st.write(clean_df.columns.tolist())

    st.markdown("---")

    # --- Filters ---------------------------------------------------
    st.markdown("### Filters")

    # Loan Status
    status_options = ["All"]
    if "Current_loan_status" in clean_df.columns:
        status_options = status_options + sorted(
            clean_df["Current_loan_status"].dropna().unique().tolist()
        )
    selected_status = st.selectbox("Loan Status", status_options)

    # Loan Purpose
    purpose_options = ["All"]
    if "loan_intent" in clean_df.columns:
        purpose_options = purpose_options + sorted(
            clean_df["loan_intent"].dropna().unique().tolist()
        )
    selected_purpose = st.selectbox("Loan Purpose", purpose_options)

    # Home Ownership
    ownership_options = ["All"]
    if "home_ownership" in clean_df.columns:
        ownership_options = ownership_options + sorted(
            clean_df["home_ownership"].dropna().unique().tolist()
        )
    selected_ownership = st.selectbox("Home Ownership", ownership_options)

    # Loan Grade
    grade_options = ["All"]
    if "loan_grade" in clean_df.columns:
        grade_options = grade_options + sorted(
            clean_df["loan_grade"].dropna().unique().tolist()
        )
    selected_grade = st.selectbox("Grade", grade_options)

    # State (if available)
    state_col = None
    for candidate in ("state", "address_state", "region"):
        if candidate in clean_df.columns:
            state_col = candidate
            break
    selected_state = None
    if state_col is not None:
        state_options = ["All"] + sorted(
            clean_df[state_col].dropna().unique().tolist()
        )
        selected_state = st.selectbox("State", state_options)

    # --- Reset Filters -------------------------------------------
    if st.button("🔄 Reset Filters", width="stretch"):
        st.session_state.clear()
        st.rerun()


# ----------------------------------------------------------------------
# Apply Filters
# ----------------------------------------------------------------------
def apply_filters(
    df,
    status: str,
    purpose: str,
    ownership: str,
    grade: str,
    state: str | None,
):
    """
    Apply the selected sidebar filters to the dataframe.

    Returns a filtered copy. Each filter is applied only when it is
    set to a concrete value (not ``"All"``).
    """
    filtered = df.copy()

    if status != "All" and "Current_loan_status" in filtered.columns:
        filtered = filtered[filtered["Current_loan_status"] == status]
    if purpose != "All" and "loan_intent" in filtered.columns:
        filtered = filtered[filtered["loan_intent"] == purpose]
    if ownership != "All" and "home_ownership" in filtered.columns:
        filtered = filtered[filtered["home_ownership"] == ownership]
    if grade != "All" and "loan_grade" in filtered.columns:
        filtered = filtered[filtered["loan_grade"] == grade]
    if state and state != "All" and state_col is not None:
        filtered = filtered[filtered[state_col] == state]

    return filtered


filtered_df = apply_filters(
    clean_df,
    selected_status,
    selected_purpose,
    selected_ownership,
    selected_grade,
    selected_state,
)

# ----------------------------------------------------------------------
# Main Dashboard
# ----------------------------------------------------------------------
st.title(f"{APP_ICON} {APP_TITLE}")
st.subheader(APP_SUBTITLE)

# --- KPI Cards ---------------------------------------------------------
kpis = compute_all_kpis(filtered_df)

st.markdown("### Key Performance Indicators")
kpi_cols = st.columns(6)

kpi_metrics = [
    ("Total Applications", format_kpi(kpis["total_loans"]), "applications"),
    ("Total Funded", format_kpi(kpis["total_funded"], "currency"), "total funded"),
    ("Total Received", format_kpi(kpis["total_received"], "currency"), "total received"),
    ("Avg Interest Rate", format_kpi(kpis["average_interest"], "percent"), "average"),
    ("Avg DTI", f"{kpis['average_dti']:.2f}", "debt-to-income"),
    ("Approval Rate", format_kpi(kpis["approval_rate"], "rate"), "of loans approved"),
]

for col, (label, value, delta_hint) in zip(kpi_cols, kpi_metrics):
    col.metric(label=label, value=value, delta=delta_hint)

st.markdown("---")

# ----------------------------------------------------------------------
# Charts
# ----------------------------------------------------------------------
st.markdown("### Visual Analytics")

charts = build_all_charts(filtered_df)

# Row 1: Status + Purpose
row1 = st.columns(2)
if charts["loan_status"] is not None:
    with row1[0]:
        st.plotly_chart(charts["loan_status"], width="stretch")
else:
    with row1[0]:
        st.info("Loan Status chart skipped: column not available.")
if charts["purpose"] is not None:
    with row1[1]:
        st.plotly_chart(charts["purpose"], width="stretch")
else:
    with row1[1]:
        st.info("Loan Purpose chart skipped: column not available.")

# Row 2: Home Ownership + Grade
row2 = st.columns(2)
if charts["home_ownership"] is not None:
    with row2[0]:
        st.plotly_chart(charts["home_ownership"], width="stretch")
else:
    with row2[0]:
        st.info("Home Ownership chart skipped: column not available.")
if charts["grade"] is not None:
    with row2[1]:
        st.plotly_chart(charts["grade"], width="stretch")
else:
    with row2[1]:
        st.info("Grade chart skipped: column not available.")

# Row 3: Top States + Monthly Trend
row3 = st.columns(2)
if charts["top_states"] is not None:
    with row3[0]:
        st.plotly_chart(charts["top_states"], width="stretch")
else:
    with row3[0]:
        st.info("Top States chart skipped: no state column in dataset.")
if charts["monthly_trend"] is not None:
    with row3[1]:
        st.plotly_chart(charts["monthly_trend"], width="stretch")
else:
    with row3[1]:
        st.info("Monthly Trend chart skipped: no issue-date column in dataset.")

# Row 4: Interest + DTI
row4 = st.columns(2)
if charts["interest"] is not None:
    with row4[0]:
        st.plotly_chart(charts["interest"], width="stretch")
else:
    with row4[0]:
        st.info("Interest Rate chart skipped: column not available.")
if charts["dti"] is not None:
    with row4[1]:
        st.plotly_chart(charts["dti"], width="stretch")
else:
    with row4[1]:
        st.info("DTI chart skipped: income data not available.")

# Row 5: Loan Amount + Correlation
row5 = st.columns(2)
if charts["loan_amount"] is not None:
    with row5[0]:
        st.plotly_chart(charts["loan_amount"], width="stretch")
else:
    with row5[0]:
        st.info("Loan Amount chart skipped: column not available.")
if charts["correlation"] is not None:
    with row5[1]:
        st.plotly_chart(charts["correlation"], width="stretch")
else:
    with row5[1]:
        st.info("Correlation Heatmap skipped: fewer than two numeric columns.")

st.markdown("---")

# ----------------------------------------------------------------------
# Business Insights
# ----------------------------------------------------------------------
st.markdown("### Business Insights")

insights = generate_all_insights(filtered_df)

insight_cols = st.columns(2)
for index, insight in enumerate(insights):
    with insight_cols[index % 2]:
        with st.container(border=True):
            st.markdown(f"**{insight['title']}**")
            st.write(insight["text"])

st.markdown("---")

# ----------------------------------------------------------------------
# Export Reports
# ----------------------------------------------------------------------
st.markdown("### 📤 Export Reports")

export_cols = st.columns(2)

with export_cols[0]:
    st.markdown("**Download PDF Report**")
    st.caption(
        "A professional summary containing KPI metrics, business "
        "insights, and dataset statistics."
    )
    if st.button("📄 Export to PDF", width="stretch"):
        try:
            pdf_bytes = generate_pdf_report(
                filtered_df,
                title=f"{APP_TITLE} Report",
            )
            if pdf_bytes is None:
                st.error("❌ Failed to generate the PDF report.")
            else:
                st.download_button(
                    label="⬇️ Download PDF",
                    data=pdf_bytes,
                    file_name=f"loanlens_report_{datetime.now():%Y%m%d_%H%M%S}.pdf",
                    mime="application/pdf",
                    width="stretch",
                )
                st.success("✅ PDF report generated successfully!")
        except Exception as exc:
            st.error(f"❌ PDF export failed: {exc}")

with export_cols[1]:
    st.markdown("**Download Excel Workbook**")
    st.caption(
        "An Excel workbook with sheets for the cleaned data, KPI "
        "summary, and business insights."
    )
    if st.button("📊 Export to Excel", width="stretch"):
        try:
            exporter = ExcelExporter(filtered_df)
            excel_bytes = exporter.generate()
            if excel_bytes is None:
                st.error("❌ Failed to generate the Excel workbook.")
            else:
                st.download_button(
                    label="⬇️ Download Excel",
                    data=excel_bytes,
                    file_name=f"loanlens_report_{datetime.now():%Y%m%d_%H%M%S}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    width="stretch",
                )
                st.success("✅ Excel workbook generated successfully!")
        except Exception as exc:
            st.error(f"❌ Excel export failed: {exc}")

# ----------------------------------------------------------------------
# Footer
# ----------------------------------------------------------------------
st.markdown("---")
st.markdown(
    "### 🌐 Live Demo\n"
    "**https://loanlens-ai-hahu8et9mwftjuknzmyxaq.streamlit.app**"
)
st.caption(
    "LoanLens AI · Built with Streamlit & Plotly · "
    f"Showing {filtered_df.shape[0]:,} of {clean_df.shape[0]:,} records"
)
