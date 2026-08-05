"""
Unit tests for ``src.reports`` (PDF + Excel report generation).

Covers the in-memory PDF builder, the in-memory Excel workbook builder,
and the legacy CSV exporter.
"""

from __future__ import annotations

import os
from io import BytesIO

import pandas as pd
import pytest

from src.reports.excel_export import ExcelExporter, ReportExporter
from src.reports.pdf_report import generate_pdf_report


# ----------------------------------------------------------------------
# PDF report tests
# ----------------------------------------------------------------------
class TestPdfReport:
    def test_generates_pdf_bytes(self, sample_df):
        """``generate_pdf_report`` returns non-empty PDF bytes."""
        pdf = generate_pdf_report(sample_df, title="Test Report")
        assert pdf is not None
        assert isinstance(pdf, bytes)
        assert len(pdf) > 0

    def test_pdf_is_valid_header(self, sample_df):
        """The generated PDF starts with the PDF magic header."""
        pdf = generate_pdf_report(sample_df, title="Test Report")
        assert pdf is not None
        assert pdf[:4] == b"%PDF"

    def test_pdf_with_custom_title(self, sample_df):
        """A custom title is accepted without error."""
        pdf = generate_pdf_report(sample_df, title="Quarterly Summary")
        assert pdf is not None and len(pdf) > 0

    def test_pdf_handles_empty_df(self):
        """An empty dataframe should not crash the generator."""
        empty = pd.DataFrame(
            {
                "Current_loan_status": pd.Series(dtype="object"),
                "loan_amnt": pd.Series(dtype="float64"),
                "customer_income": pd.Series(dtype="float64"),
                "loan_int_rate": pd.Series(dtype="float64"),
                "loan_intent": pd.Series(dtype="object"),
                "loan_grade": pd.Series(dtype="object"),
                "customer_age": pd.Series(dtype="float64"),
                "employment_duration": pd.Series(dtype="float64"),
                "cred_hist_length": pd.Series(dtype="float64"),
            }
        )
        pdf = generate_pdf_report(empty, title="Empty Report")
        # May return bytes (if generation succeeds) or None (defensive).
        assert pdf is None or isinstance(pdf, bytes)


# ----------------------------------------------------------------------
# Excel report tests
# ----------------------------------------------------------------------
class TestExcelExporter:
    def test_generates_excel_bytes(self, sample_df):
        """``ExcelExporter.generate`` returns non-empty xlsx bytes."""
        exporter = ExcelExporter(sample_df)
        result = exporter.generate()
        assert result is not None
        assert isinstance(result, bytes)
        # xlsx files are ZIP archives; ensure a reasonable minimum size.
        assert len(result) > 1000

    def test_excel_has_expected_sheets(self, sample_df):
        """The workbook contains the three expected sheets."""
        exporter = ExcelExporter(sample_df)
        result = exporter.generate()
        assert result is not None

        from openpyxl import load_workbook

        workbook = load_workbook(BytesIO(result))
        sheet_names = workbook.sheetnames
        assert "Cleaned Data" in sheet_names
        assert "KPI Summary" in sheet_names
        assert "Business Insights" in sheet_names

    def test_excel_kpi_sheet_content(self, sample_df):
        """The KPI Summary sheet contains the expected metric labels."""
        exporter = ExcelExporter(sample_df)
        result = exporter.generate()
        assert result is not None

        from openpyxl import load_workbook

        workbook = load_workbook(BytesIO(result))
        sheet = workbook["KPI Summary"]
        values = [row[0] for row in sheet.iter_rows(values_only=True)]
        assert "Total Applications" in values
        assert "Approval Rate" in values


# ----------------------------------------------------------------------
# Legacy CSV exporter tests
# ----------------------------------------------------------------------
class TestReportExporter:
    def test_generates_all_reports(self, sample_df, tmp_path):
        """``generate_reports`` writes all CSV report files."""
        exporter = ReportExporter(sample_df, output_dir=str(tmp_path))
        exporter.generate_reports()

        expected_files = [
            "summary_report.csv",
            "current_loan_status.csv",
            "loan_grade_report.csv",
            "loan_intent_report.csv",
            "home_ownership_report.csv",
            "interest_rate_statistics.csv",
        ]
        for filename in expected_files:
            assert os.path.exists(os.path.join(str(tmp_path), filename))

    def test_summary_report_content(self, sample_df, tmp_path):
        """The summary report contains the expected metrics."""
        exporter = ReportExporter(sample_df, output_dir=str(tmp_path))
        exporter.dataset_summary()

        path = os.path.join(str(tmp_path), "summary_report.csv")
        report = pd.read_csv(path)
        assert "Metric" in report.columns
        assert "Value" in report.columns
        assert "Total Customers" in report["Metric"].tolist()

    def test_output_dir_created(self, sample_df, tmp_path):
        """The exporter creates the output directory if missing."""
        nested = os.path.join(str(tmp_path), "sub", "reports")
        exporter = ReportExporter(sample_df, output_dir=nested)
        exporter.dataset_summary()
        assert os.path.isdir(nested)
