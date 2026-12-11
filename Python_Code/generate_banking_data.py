# ======================================================
# Banking & Financial Risk Analytics Platform
# Phase 1 - Synthetic Data Generation
# ======================================================

import pandas as pd
from faker import Faker
import random

# ------------------------------------------------------
# Configuration
# ------------------------------------------------------

fake = Faker("en_IN")

NUM_BRANCHES = 20
NUM_CUSTOMERS = 500
NUM_LOANS = 700
NUM_REPAYMENTS = 3000

# ------------------------------------------------------
# Master Lists
# ------------------------------------------------------

CITY_LIST = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Pune",
    "Delhi",
    "Ahmedabad",
    "Kolkata",
    "Jaipur",
    "Lucknow",
    "Visakhapatnam",
    "Coimbatore",
    "Indore",
    "Nagpur",
    "Bhopal",
    "Surat",
    "Patna",
    "Kochi",
    "Vijayawada",
    "Mysore"
]

REGION_LIST = [
    "North",
    "South",
    "East",
    "West"
]

EMPLOYMENT_TYPES = [
    "Salaried",
    "Self-Employed",
    "Business Owner",
    "Retired"
]

LOAN_TYPES = [
    "Personal Loan",
    "Home Loan",
    "Vehicle Loan"
]

LOAN_STATUS = [
    "Approved",
    "Pending",
    "Rejected"
]

PAYMENT_STATUS = [
    "Paid",
    "Partial",
    "Missed"
]

# ------------------------------------------------------
# Branch Dataset
# ------------------------------------------------------

def create_branch_registry():

    branch_records = []

    for branch_num in range(1, NUM_BRANCHES + 1):

        branch_records.append({
            "Branch_ID": f"BR{branch_num:03}",
            "Branch_Name": f"{CITY_LIST[branch_num - 1]} Financial Center",
            "City": CITY_LIST[branch_num - 1],
            "Region": random.choice(REGION_LIST)
        })

    return pd.DataFrame(branch_records)

# ------------------------------------------------------
# Customer Dataset
# ------------------------------------------------------

def create_customer_master():

    customer_records = []

    for customer_num in range(1, NUM_CUSTOMERS + 1):

        customer_records.append({
            "Customer_ID": f"CUST{customer_num:04}",
            "Customer_Name": fake.name(),
            "Age": random.randint(18, 75),
            "Gender": random.choice(
                ["Male", "Female", "Other"]
            ),
            "Employment_Type": random.choice(
                EMPLOYMENT_TYPES
            ),
            "Monthly_Income": random.randint(
                15000,
                300000
            ),
            "City": random.choice(
                CITY_LIST
            ),
            "Branch_ID": random.choice(
                branch_registry["Branch_ID"].tolist()
            )
        })

    return pd.DataFrame(customer_records)

# ------------------------------------------------------
# Loan Dataset
# ------------------------------------------------------

def create_loan_register():

    loan_records = []

    for loan_num in range(1, NUM_LOANS + 1):

        selected_customer = customer_master.sample(
            n=1
        ).iloc[0]

        loan_amount = random.randint(
            50000,
            5000000
        )

        tenure = random.choice(
            [12, 24, 36, 48, 60, 120, 180, 240, 360]
        )

        emi_amount = round(
            loan_amount / tenure,
            2
        )

        loan_records.append({

            "Loan_ID": f"LOAN{loan_num:05}",

            "Customer_ID":
                selected_customer["Customer_ID"],

            "Loan_Type":
                random.choice(LOAN_TYPES),

            "Loan_Amount":
                loan_amount,

            "Interest_Rate":
                round(
                    random.uniform(6.5, 16.5),
                    2
                ),

            "Loan_Tenure_Months":
                tenure,

            "EMI_Amount":
                emi_amount,

            "Application_Date":
                fake.date_between(
                    start_date="-3y",
                    end_date="today"
                ),

            "Loan_Status":
                random.choice(LOAN_STATUS),

            "Branch_ID":
                selected_customer["Branch_ID"]
        })

    return pd.DataFrame(loan_records)

# ------------------------------------------------------
# Repayment Dataset
# ------------------------------------------------------

def create_repayment_ledger():

    repayment_records = []

    for repayment_num in range(1, NUM_REPAYMENTS + 1):

        selected_loan = loan_register.sample(
            n=1
        ).iloc[0]

        amount_due = round(
            selected_loan["EMI_Amount"],
            2
        )

        payment_status = random.choice(
            PAYMENT_STATUS
        )

        if payment_status == "Paid":
            amount_paid = amount_due

        elif payment_status == "Partial":
            amount_paid = round(
                amount_due * random.uniform(0.30, 0.90),
                2
            )

        else:
            amount_paid = 0

        due_date = fake.date_between(
            start_date="-2y",
            end_date="today"
        )

        repayment_records.append({

            "Repayment_ID":
                f"PAY{repayment_num:06}",

            "Loan_ID":
                selected_loan["Loan_ID"],

            "Due_Date":
                due_date,

            "Payment_Date":
                fake.date_between(
                    start_date=due_date,
                    end_date="today"
                ),

            "Amount_Due":
                amount_due,

            "Amount_Paid":
                amount_paid,

            "Payment_Status":
                payment_status
        })

    return pd.DataFrame(
        repayment_records
    )

# ------------------------------------------------------
# Controlled Data Quality Issues
# ------------------------------------------------------

def inject_data_quality_issues():

    global customer_master
    global loan_register

    # Missing Income Values

    customer_master.loc[
        customer_master.sample(
            n=15,
            random_state=10
        ).index,
        "Monthly_Income"
    ] = None

    # Invalid Ages

    invalid_age_rows = customer_master.sample(
        n=10,
        random_state=20
    ).index

    invalid_age_values = [
        16, 17, 15, 95, 110,
        120, 99, 14, 105, 115
    ]

    for row, age in zip(
        invalid_age_rows,
        invalid_age_values
    ):
        customer_master.loc[row, "Age"] = age

    # Duplicate Customer Records

    duplicate_customers = customer_master.sample(
        n=10,
        random_state=30
    )

    customer_master = pd.concat(
        [customer_master, duplicate_customers],
        ignore_index=True
    )

    # Status Inconsistencies

    inconsistent_status_rows = loan_register.sample(
        n=20,
        random_state=40
    ).index

    loan_register.loc[
        inconsistent_status_rows[:10],
        "Loan_Status"
    ] = "approved"

    loan_register.loc[
        inconsistent_status_rows[10:],
        "Loan_Status"
    ] = "APPROVED"

    # Negative Loan Amounts

    invalid_loan_rows = loan_register.sample(
        n=5,
        random_state=50
    ).index

    loan_register.loc[
        invalid_loan_rows,
        "Loan_Amount"
    ] = -50000

    print("\nControlled Data Quality Issues Added")

# ------------------------------------------------------
# Export Workbook
# ------------------------------------------------------

def export_raw_workbook():

    output_file = "../Excel/Banking_Risk_Analysis_Raw.xlsx"

    with pd.ExcelWriter(
        output_file,
        engine="openpyxl"
    ) as writer:

        branch_registry.to_excel(
            writer,
            sheet_name="Branch_Details",
            index=False
        )

        customer_master.to_excel(
            writer,
            sheet_name="Customer_Details",
            index=False
        )

        loan_register.to_excel(
            writer,
            sheet_name="Loan_Applications",
            index=False
        )

        repayment_ledger.to_excel(
            writer,
            sheet_name="Repayment_History",
            index=False
        )

    print(
        f"\nWorkbook Created Successfully: {output_file}"
    )

# ======================================================
# Main Program
# ======================================================

branch_registry = create_branch_registry()

customer_master = create_customer_master()

loan_register = create_loan_register()

repayment_ledger = create_repayment_ledger()

inject_data_quality_issues()

export_raw_workbook()

print("\nTotal Branches:", len(branch_registry))
print("Total Customers:", len(customer_master))
print("Total Loans:", len(loan_register))
print("Total Repayments:", len(repayment_ledger))