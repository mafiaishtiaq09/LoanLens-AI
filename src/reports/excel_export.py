"""
Excel / CSV report generation utilities for LoanLens AI.

Two complementary exporters are provided:

* ``ReportExporter``  - legacy CSV exporter (kept for backward
  compatibility, unchanged).
* ``ExcelExporter``   - modern in-memory ``.xlsx`` workbook builder
  containing the cleaned data, KPI summary, and business insights.

The ``ExcelExporter`` writes everything to an ``io.BytesIO`` buffer so
it can be handed directly to a Streamlit ``download_button`` without
touching the filesystem.
"""

from __future__ import annotations

import os
from io import BytesIO
from typing import Optional

import pandas as pd

from src.analytics.insights import generate_all_insights
from src.analytics.kpi import compute_all_kpis, format_kpi
from src.utils.config import REPORTS_DIR
from src.utils.helpers import ensure_directory


# ======================================================================
# Legacy CSV exporter (kept unchanged for backward compatibility)
# ======================================================================
class ReportExporter:
    """
    Exports business reports as CSV files in the reports directory.
    """

    def __init__(self, dataframe, output_dir=REPORTS_DIR):
        self.df = dataframe
        self.output_dir = ensure_directory(output_dir)

    # -----------------------------
    # Dataset Summary
    # -----------------------------
    def dataset_summary(self, filename="summary_report.csv"):
        summary = {
            "Total Customers": len(self.df),
            "Total Columns": self.df.shape[1],
            "Missing Values": self.df.isnull().sum().sum(),
            "Duplicate Rows": self.df.duplicated().sum(),
            "Average Age": round(self.df["customer_age"].mean(), 2),
            "Average Employment Duration": round(self.df["employment_duration"].mean(), 2),
            "Average Interest Rate": round(self.df["loan_int_rate"].mean(), 2),
            "Average Credit History": round(self.df["cred_hist_length"].mean(), 2),
        }
        report = pd.DataFrame(summary.items(), columns=["Metric", "Value"])
        self._save(report, filename)
        print("✅ Summary Report Saved")

    # -----------------------------
    # Loan Status Report
    # -----------------------------
    def loan_status_report(self, filename="current_loan_status.csv"):
        series = self.df["Current_loan_status"].value_counts()
        series.to_csv(os.path.join(self.output_dir, filename))
        print("✅ Current Loan Status Report Saved")

    # -----------------------------
    # Loan Grade Report
    # -----------------------------
    def loan_grade_report(self, filename="loan_grade_report.csv"):
        series = self.df["loan_grade"].value_counts()
        series.to_csv(os.path.join(self.output_dir, filename))
        print("✅ Loan Grade Report Saved")

    # -----------------------------
    # Loan Intent Report
    # -----------------------------
    def loan_intent_report(self, filename="loan_intent_report.csv"):
        series = self.df["loan_intent"].value_counts()
        series.to_csv(os.path.join(self.output_dir, filename))
        print("✅ Loan Intent Report Saved")

    # -----------------------------
    # Home Ownership Report
    # -----------------------------
    def home_ownership_report(self, filename="home_ownership_report.csv"):
        series = self.df["home_ownership"].value_counts()
        series.to_csv(os.path.join(self.output_dir, filename))
        print("✅ Home Ownership Report Saved")

    # -----------------------------
    # Interest Rate Statistics
    # -----------------------------
    def interest_rate_statistics(self, filename="interest_rate_statistics.csv"):
        series = self.df["loan_int_rate"].describe()
        series.to_csv(os.path.join(self.output_dir, filename))
        print("✅ Interest Rate Statistics Saved")

    # -----------------------------
    # Generate All Reports
    # -----------------------------
    def generate_reports(self):
        """Generate all standard CSV reports."""
        print("\nGenerating Reports...\n")

        self.dataset_summary()
        self.loan_status_report()
        self.loan_grade_report()
        self.loan_intent_report()
        self.home_ownership_report()
        self.interest_rate_statistics()

        print("\n🎉 All Reports Generated Successfully!")

    # -----------------------------
    # Internal helper
    # -----------------------------
    def _save(self, dataframe, filename):
        """Save a dataframe to the output directory."""
        file_path = os.path.join(self.output_dir, filename)
        dataframe.to_csv(file_path, index=False)
        return file_path


# ======================================================================
# Modern in-memory Excel exporter
# ======================================================================
class ExcelExporter:
    """
    Builds an in-memory Excel workbook from a cleaned dataframe.

    The workbook contains:
        * Sheet "Cleaned Data"      - the full (filtered) dataframe
        * Sheet "KPI Summary"       - computed key performance indicators
        * Sheet "Business Insights" - automatic business insight sentences
    """

    def __init__(self, dataframe):
        self.df = dataframe

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------
    def generate(self) -> Optional[bytes]:
        """
        Generate the Excel workbook and return it as bytes.

        Returns
        -------
        Optional[bytes]
            ``.xlsx`` file contents, or ``None`` on failure.
        """
        try:
            buffer = BytesIO()

            with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                self._write_cleaned_data(writer)
                self._write_kpi_summary(writer)
                self._write_business_insights(writer)

            buffer.seek(0)
            return buffer.getvalue()

        except Exception as exc:  # pragma: no cover - defensive boundary
            print(f"[EXCEL] Error generating workbook: {exc}")
            return None

    # ------------------------------------------------------------------
    # Sheet writers
    # ------------------------------------------------------------------
    def _write_cleaned_data(self, writer):
        """Write the cleaned (filtered) dataframe to the first sheet."""
        self.df.to_excel(writer, sheet_name="Cleaned Data", index=False)

    def _write_kpi_summary(self, writer):
        """Write the KPI summary table to the second sheet."""
        kpis = compute_all_kpis(self.df)

        rows = [
            {"Metric": "Total Applications", "Value": format_kpi(kpis["total_loans"])},
            {"Metric": "Total Funded", "Value": format_kpi(kpis["total_funded"], "currency")},
            {"Metric": "Total Received", "Value": format_kpi(kpis["total_received"], "currency")},
            {"Metric": "Average Interest Rate", "Value": format_kpi(kpis["average_interest"], "percent")},
            {"Metric": "Average DTI", "Value": f"{kpis['average_dti']:.2f}"},
            {"Metric": "Approval Rate", "Value": format_kpi(kpis["approval_rate"], "rate")},
        ]

        kpi_df = pd.DataFrame(rows)
        kpi_df.to_excel(writer, sheet_name="KPI Summary", index=False)

    def _write_business_insights(self, writer):
        """Write the automatic business insights to the third sheet."""
        insights = generate_all_insights(self.df)

        rows = [
            {"Title": insight["title"], "Insight": insight["text"]}
            for insight in insights
        ]

        insights_df = pd.DataFrame(rows)
        insights_df.to_excel(writer, sheet_name="Business Insights", index=False)
