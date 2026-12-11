import pandas as pd


def calculate_kpis(data):

    customer_df = data["Customer_Details"]
    loan_df = data["Loan_Applications"]
    repayment_df = data["Repayment_History"]
    branch_df = data["Branch_Details"]

    total_customers = customer_df["Customer_ID"].nunique()

    total_loans = loan_df["Loan_ID"].nunique()

    total_loan_amount = loan_df["Loan_Amount"].sum()

    repayments_received = repayment_df["Amount_Paid"].sum()

    if "Outstanding_Amount" in repayment_df.columns:
        outstanding_amount = repayment_df[
            "Outstanding_Amount"
        ].sum()
    else:
        outstanding_amount = (
            repayment_df["Amount_Due"]
            - repayment_df["Amount_Paid"]
        ).clip(lower=0).sum()

    if "Overdue_Days" in repayment_df.columns:
        overdue_loan_count = repayment_df[
            repayment_df["Overdue_Days"] > 0
        ]["Loan_ID"].nunique()
    else:
        overdue_loan_count = 0

    branch_performance = (
        loan_df.groupby("Branch_ID")
        .agg(
            Total_Loans=("Loan_ID", "count"),
            Total_Loan_Amount=("Loan_Amount", "sum")
        )
        .reset_index()
        .merge(
            branch_df[
                ["Branch_ID", "Branch_Name"]
            ],
            on="Branch_ID",
            how="left"
        )
    )

    loan_category_summary = (
        loan_df.groupby("Loan_Type")
        .agg(
            Total_Loans=("Loan_ID", "count"),
            Total_Loan_Amount=("Loan_Amount", "sum")
        )
        .reset_index()
    )

    risk_distribution = pd.DataFrame()

    if "Risk_Category" in repayment_df.columns:

        risk_distribution = (
            repayment_df.groupby("Risk_Category")
            .agg(
                Total_Accounts=(
                    "Repayment_ID",
                    "count"
                ),
                Outstanding_Amount=(
                    "Outstanding_Amount",
                    "sum"
                )
            )
            .reset_index()
        )

    summary = {
        "total_customers": int(total_customers),
        "total_loans": int(total_loans),
        "total_loan_amount": float(total_loan_amount),
        "repayments_received": float(
            repayments_received
        ),
        "outstanding_amount": float(
            outstanding_amount
        ),
        "overdue_loan_count": int(
            overdue_loan_count
        )
    }

    return {
        "kpis": summary,
        "branch_performance": branch_performance,
        "loan_category_summary": loan_category_summary,
        "risk_distribution": risk_distribution
    }


def build_ai_context(results):

    return {
        "total_customers":
            results["kpis"]["total_customers"],

        "total_loans":
            results["kpis"]["total_loans"],

        "total_loan_amount":
            round(
                results["kpis"][
                    "total_loan_amount"
                ],
                2
            ),

        "repayments_received":
            round(
                results["kpis"][
                    "repayments_received"
                ],
                2
            ),

        "outstanding_amount":
            round(
                results["kpis"][
                    "outstanding_amount"
                ],
                2
            ),

        "overdue_loan_count":
            results["kpis"][
                "overdue_loan_count"
            ]
    }