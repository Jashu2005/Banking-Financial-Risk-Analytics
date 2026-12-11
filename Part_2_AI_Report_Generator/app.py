from report_builder import (
    generate_management_report
)

import streamlit as st
import pandas as pd

from validation import load_and_validate_workbook

from analysis import (
    calculate_kpis,
    build_ai_context
)

from ai_report import (
    generate_executive_summary,
    answer_manager_question,
    generate_insights_and_recommendations
)

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Banking Risk Analytics AI Assistant",
    page_icon="🏦",
    layout="wide"
)

st.title(
    "🏦 Banking & Financial Risk Analytics AI Assistant"
)

st.markdown(
    """
Upload the final banking workbook to:
- Validate Excel sheets
- Calculate KPIs
- Generate AI summaries
- Ask management questions
- Generate insights
"""
)

# ---------------------------------------------------
# FILE UPLOAD
# ---------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Banking_Risk_Analysis_Final.xlsx",
    type=["xlsx"]
)

# ---------------------------------------------------
# MAIN WORKFLOW
# ---------------------------------------------------

if uploaded_file:

    try:

        data = load_and_validate_workbook(
            uploaded_file
        )

        st.success(
            "Workbook validated successfully."
        )

        customer_df = data["Customer_Details"]
        loan_df = data["Loan_Applications"]
        repayment_df = data["Repayment_History"]
        branch_df = data["Branch_Details"]

        # -------------------------------------------
        # RECORD COUNTS
        # -------------------------------------------

        st.subheader("Record Counts")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Customers",
            len(customer_df)
        )

        c2.metric(
            "Loans",
            len(loan_df)
        )

        c3.metric(
            "Repayments",
            len(repayment_df)
        )

        c4.metric(
            "Branches",
            len(branch_df)
        )

        # -------------------------------------------
        # SHEET PREVIEW
        # -------------------------------------------

        st.subheader(
            "Workbook Preview"
        )

        preview_sheet = st.selectbox(
            "Select Sheet",
            list(data.keys())
        )

        st.dataframe(
            data[preview_sheet].head()
        )

        # -------------------------------------------
        # KPI ANALYSIS
        # -------------------------------------------

        results = calculate_kpis(data)

        kpis = results["kpis"]

        st.subheader(
            "Financial KPI Summary"
        )

        r1, r2 = st.columns(2)

        with r1:

            st.metric(
                "Total Customers",
                kpis["total_customers"]
            )

            st.metric(
                "Total Loans",
                kpis["total_loans"]
            )

            st.metric(
                "Overdue Loans",
                kpis["overdue_loan_count"]
            )

        with r2:

            st.metric(
                "Total Loan Amount",
                f"{kpis['total_loan_amount']:,.0f}"
            )

            st.metric(
                "Repayments Received",
                f"{kpis['repayments_received']:,.0f}"
            )

            st.metric(
                "Outstanding Amount",
                f"{kpis['outstanding_amount']:,.0f}"
            )

        # -------------------------------------------
        # BRANCH SUMMARY
        # -------------------------------------------

        st.subheader(
            "Branch Performance"
        )

        st.dataframe(
            results["branch_performance"]
        )

        # -------------------------------------------
        # LOAN CATEGORY SUMMARY
        # -------------------------------------------

        st.subheader(
            "Loan Category Summary"
        )

        st.dataframe(
            results["loan_category_summary"]
        )

        # -------------------------------------------
        # AI CONTEXT
        # -------------------------------------------

        context = build_ai_context(
            results
        )

        # -------------------------------------------
        # EXECUTIVE SUMMARY
        # -------------------------------------------

        st.subheader(
            "AI Executive Summary"
        )

        if st.button(
            "Generate Executive Summary"
        ):

            summary = (
                generate_executive_summary(
                    context
                )
            )

            st.write(summary)

        # -------------------------------------------
        # ASK AI
        # -------------------------------------------

        st.subheader(
            "Ask AI About The Data"
        )

        user_question = st.text_input(
            "Enter a management question"
        )

        if st.button(
            "Ask AI"
        ):

            if user_question:

                answer = (
                    answer_manager_question(
                        user_question,
                        context
                    )
                )

                st.write(answer)

        # -------------------------------------------
        # INSIGHTS
        # -------------------------------------------

        st.subheader(
            "AI Insights & Recommendations"
        )

        if st.button(
            "Generate Insights"
        ):

            insights = (
                generate_insights_and_recommendations(
                    context
                )
            )

            st.write(insights)

    except Exception as e:

        st.error(
            f"Validation Error: {str(e)}"
        )

# -------------------------------------------
# REPORT GENERATION
# -------------------------------------------

st.subheader(
    "Generate Management Report"
)

if st.button(
    "Create Word Report"
):

    summary = generate_executive_summary(
        context
    )

    insights = (
        generate_insights_and_recommendations(
            context
        )
    )

    report_file = (
        generate_management_report(
            kpi_results=kpis,
            executive_summary=summary,
            insights_text=insights
        )
    )

    st.success(
        f"Report Created: {report_file}"
    )