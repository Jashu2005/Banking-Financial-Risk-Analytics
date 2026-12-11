from docx import Document
from docx.shared import Inches
from datetime import datetime
import os


def generate_management_report(
    kpi_results,
    executive_summary,
    insights_text,
    output_folder="sample_reports"
):
    """
    Generates a management report in Word format
    """

    os.makedirs(output_folder, exist_ok=True)

    report_path = os.path.join(
        output_folder,
        f"Banking_Management_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    )

    document = Document()

    # --------------------------------------------------
    # Cover Page
    # --------------------------------------------------

    document.add_heading(
        "Banking & Financial Risk Analytics",
        level=0
    )

    document.add_paragraph(
        "AI-Powered Financial Analysis & Report Generator"
    )

    document.add_paragraph(
        f"Generated Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
    )

    document.add_paragraph(
        "Data Source: Banking_Risk_Analysis_Final.xlsx"
    )

    document.add_paragraph(
        "Disclaimer: All records are synthetic training data."
    )

    document.add_page_break()

    # --------------------------------------------------
    # Executive Summary
    # --------------------------------------------------

    document.add_heading(
        "Executive Summary",
        level=1
    )

    document.add_paragraph(
        executive_summary
    )

    # --------------------------------------------------
    # Portfolio Overview
    # --------------------------------------------------

    document.add_heading(
        "Portfolio Overview",
        level=1
    )

    table = document.add_table(
        rows=1,
        cols=2
    )

    table.style = "Table Grid"

    hdr = table.rows[0].cells
    hdr[0].text = "Metric"
    hdr[1].text = "Value"

    for key, value in kpi_results.items():

        row = table.add_row().cells

        row[0].text = str(key)

        row[1].text = str(value)

    # --------------------------------------------------
    # Repayment Performance
    # --------------------------------------------------

    document.add_heading(
        "Repayment Performance",
        level=1
    )

    document.add_paragraph(
        f"Repayments Received: "
        f"{kpi_results.get('repayments_received',0):,.2f}"
    )

    document.add_paragraph(
        f"Outstanding Amount: "
        f"{kpi_results.get('outstanding_amount',0):,.2f}"
    )

    document.add_paragraph(
        f"Overdue Loans: "
        f"{kpi_results.get('overdue_loan_count',0)}"
    )

    # --------------------------------------------------
    # Management Insights
    # --------------------------------------------------

    document.add_heading(
        "Management Insights & Recommendations",
        level=1
    )

    document.add_paragraph(
        insights_text
    )

    # --------------------------------------------------
    # Methodology
    # --------------------------------------------------

    document.add_heading(
        "Methodology & Limitations",
        level=1
    )

    document.add_paragraph(
        """
This report was generated using Python,
Pandas, Streamlit, and a local Ollama AI model.

All calculations were performed in Python.

AI was used only to explain results and
generate insights.

Synthetic project data should not be
treated as real banking information.

Human review is required before any
management decision.
"""
    )

    document.save(
        report_path
    )

    return report_path