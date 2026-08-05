"""
PDF report generation for LoanLens AI.

Builds a professional, branded PDF summary report using ``reportlab``.
The report includes a KPI summary, business insights, and a dataset
summary derived from the supplied (preferably filtered) dataframe.

All generation happens in-memory via ``io.BytesIO`` so that the result
can be handed directly to a Streamlit ``download_button`` without ever
touching the filesystem.
"""

from __future__ import annotations

from datetime import datetime
from io import BytesIO
from typing import Optional

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from src.analytics.insights import generate_all_insights
from src.analytics.kpi import compute_all_kpis, format_kpi

# ----------------------------------------------------------------------
# Brand / styling constants
# ----------------------------------------------------------------------
BRAND_COLOR = colors.HexColor("#1F4E79")
ACCENT_COLOR = colors.HexColor("#2E86C1")
LIGHT_GREY = colors.HexColor("#F2F2F2")
BORDER_GREY = colors.HexColor("#D9D9D9")

PAGE_SIZE = A4


def _build_styles():
    """Create and return the paragraph styles used in the report."""
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "BrandTitle",
        parent=styles["Title"],
        fontSize=24,
        leading=28,
        textColor=BRAND_COLOR,
        alignment=TA_CENTER,
        spaceAfter=6,
    )

    subtitle_style = ParagraphStyle(
        "BrandSubtitle",
        parent=styles["Normal"],
        fontSize=12,
        leading=16,
        textColor=ACCENT_COLOR,
        alignment=TA_CENTER,
        spaceAfter=14,
    )

    section_style = ParagraphStyle(
        "SectionTitle",
        parent=styles["Heading2"],
        fontSize=15,
        leading=18,
        textColor=BRAND_COLOR,
        spaceBefore=14,
        spaceAfter=8,
    )

    body_style = ParagraphStyle(
        "BrandBody",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        alignment=TA_LEFT,
        spaceAfter=6,
    )

    insight_style = ParagraphStyle(
        "InsightText",
        parent=styles["Normal"],
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#333333"),
        spaceAfter=12,
    )

    footer_style = ParagraphStyle(
        "FooterText",
        parent=styles["Normal"],
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#666666"),
        alignment=TA_CENTER,
    )

    return {
        "title": title_style,
        "subtitle": subtitle_style,
        "section": section_style,
        "body": body_style,
        "insight": insight_style,
        "footer": footer_style,
    }


def _clean_insight_text(text: str) -> str:
    """
    Strip Markdown bold markers from an insight string.

    reportlab's Paragraph does not understand ``**bold**`` syntax, so
    the double-asterisk emphasis is removed before rendering.
    """
    return text.replace("**", "")


def _dataset_summary_rows(df) -> list:
    """
    Build the dataset summary table rows.

    Returns a list of ``[metric, value]`` pairs. Defensive: missing
    columns are skipped rather than raising.
    """
    rows = [
        ["Total Records", f"{df.shape[0]:,}"],
        ["Total Columns", f"{df.shape[1]}"],
        ["Missing Values", f"{int(df.isnull().sum().sum()):,}"],
        ["Duplicate Rows", f"{int(df.duplicated().sum()):,}"],
    ]

    summary_fields = {
        "Average Age": "customer_age",
        "Average Income": "customer_income",
        "Average Loan Amount": "loan_amnt",
        "Average Interest Rate": "loan_int_rate",
        "Average Employment": "employment_duration",
        "Average Credit History": "cred_hist_length",
    }

    import pandas as pd

    for label, column in summary_fields.items():
        if column in df.columns:
            value = df[column].astype("float64").mean()
            rows.append([label, f"{value:,.2f}"])

    return rows


def _kpi_rows(kpis: dict) -> list:
    """
    Build the KPI summary table rows from the KPI dict.

    Returns a list of ``[metric, value]`` pairs.
    """
    return [
        ["Total Applications", format_kpi(kpis["total_loans"])],
        ["Total Funded", format_kpi(kpis["total_funded"], "currency")],
        ["Total Received", format_kpi(kpis["total_received"], "currency")],
        ["Average Interest Rate", format_kpi(kpis["average_interest"], "percent")],
        ["Average DTI", f"{kpis['average_dti']:.2f}"],
        ["Approval Rate", format_kpi(kpis["approval_rate"], "rate")],
    ]


def _make_table(data: list, col_widths=None) -> Table:
    """
    Create a styled reportlab table from a list of rows.
    """
    table = Table(data, colWidths=col_widths, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), BRAND_COLOR),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#333333")),
                ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_GREY]),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GREY),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def _footer(canvas, doc):
    """
    Draw the page footer on each page.
    """
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.HexColor("#666666"))
    text = "Generated by LoanLens AI"
    canvas.drawCentredString(
        PAGE_SIZE[0] / 2.0,
        12 * mm,
        text,
    )
    canvas.restoreState()


def generate_pdf_report(df, title: str = "LoanLens AI Report") -> Optional[bytes]:
    """
    Generate a PDF report and return it as in-memory bytes.

    Parameters
    ----------
    df : pandas.DataFrame
        The (filtered) dataframe to summarise in the report.
    title : str
        Main title shown at the top of the report.

    Returns
    -------
    Optional[bytes]
        The PDF file contents as bytes, or ``None`` on failure.
    """
    try:
        buffer = BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=PAGE_SIZE,
            leftMargin=20 * mm,
            rightMargin=20 * mm,
            topMargin=20 * mm,
            bottomMargin=20 * mm,
            title=f"{title} - {datetime.now():%Y-%m-%d}",
            author="LoanLens AI",
        )

        styles = _build_styles()
        kpis = compute_all_kpis(df)
        insights = generate_all_insights(df)

        generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        subtitle = f"Comprehensive Bank Loan Analytics Summary · Generated {generated_at}"

        story = [
            Paragraph(title, styles["title"]),
            Paragraph(subtitle, styles["subtitle"]),
            Spacer(1, 6 * mm),
        ]

        # ------------------------------------------------------------------
        # 1. KPI Summary
        # ------------------------------------------------------------------
        story.append(Paragraph("KPI Summary", styles["section"]))
        kpi_table = _make_table(
            [["Metric", "Value"]] + _kpi_rows(kpis),
            col_widths=[90 * mm, 60 * mm],
        )
        story.append(kpi_table)
        story.append(Spacer(1, 6 * mm))

        # ------------------------------------------------------------------
        # 2. Business Insights
        # ------------------------------------------------------------------
        story.append(Paragraph("Business Insights", styles["section"]))
        for insight in insights:
            text = _clean_insight_text(insight["text"])
            story.append(Paragraph(f"• {text}", styles["insight"]))

        story.append(Spacer(1, 6 * mm))

        # ------------------------------------------------------------------
        # 3. Dataset Summary
        # ------------------------------------------------------------------
        story.append(Paragraph("Dataset Summary", styles["section"]))
        dataset_table = _make_table(
            [["Metric", "Value"]] + _dataset_summary_rows(df),
            col_widths=[90 * mm, 60 * mm],
        )
        story.append(dataset_table)

        # ------------------------------------------------------------------
        # Build document
        # ------------------------------------------------------------------
        doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
        buffer.seek(0)
        return buffer.getvalue()

    except Exception as exc:  # pragma: no cover - defensive boundary
        print(f"[PDF] Error generating report: {exc}")
        return None
