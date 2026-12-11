# Banking & Financial Risk Analytics Platform

# Data Dictionary

## Record Counts

| Dataset | Records |
|----------|----------|
| Customer_Details | 500 |
| Loan_Applications | 700 |
| Repayment_History | 3000 |
| Branch_Details | 20 |

---

# Primary Keys

Customer_Details
- Customer_ID

Loan_Applications
- Loan_ID

Repayment_History
- Repayment_ID

Branch_Details
- Branch_ID

---

# Foreign Key Relationships

Customer_Details.Branch_ID
→ Branch_Details.Branch_ID

Loan_Applications.Customer_ID
→ Customer_Details.Customer_ID

Loan_Applications.Branch_ID
→ Branch_Details.Branch_ID

Repayment_History.Loan_ID
→ Loan_Applications.Loan_ID

---

# Unique ID Strategy

Customer_ID
CUST0001 → CUST0500

Loan_ID
LOAN00001 → LOAN00700

Repayment_ID
PAY000001 → PAY003000

Branch_ID
BR001 → BR020

---

# Synthetic Data Privacy Strategy

- All records will be fictional.
- No real customer information will be used.
- Names will be synthetically generated.
- Banking records will be randomly generated.
- No personally identifiable information will be included.

---

# Planned Data Quality Issues

- Missing Values
- Duplicate Records
- Invalid Ages
- Inconsistent Status Labels
- Inconsistent Date Formats
- Unusual Income Values
- Invalid Numeric Values

# Customer_Details

| Column Name | Data Type |
|------------|-----------|
| Customer_ID | Text |
| Customer_Name | Text |
| Age | Integer |
| Gender | Text |
| Employment_Type | Text |
| Monthly_Income | Decimal |
| City | Text |
| Branch_ID | Text |

# Loan_Applications

| Column Name | Data Type |
|------------|-----------|
| Loan_ID | Text |
| Customer_ID | Text |
| Loan_Type | Text |
| Loan_Amount | Decimal |
| Interest_Rate | Decimal |
| Loan_Tenure_Months | Integer |
| EMI_Amount | Decimal |
| Application_Date | Date |
| Loan_Status | Text |
| Branch_ID | Text |

# Repayment_History

| Column Name | Data Type |
|------------|-----------|
| Repayment_ID | Text |
| Loan_ID | Text |
| Due_Date | Date |
| Payment_Date | Date |
| Amount_Due | Decimal |
| Amount_Paid | Decimal |
| Payment_Status | Text |

# Branch_Details

| Column Name | Data Type |
|------------|-----------|
| Branch_ID | Text |
| Branch_Name | Text |
| City | Text |
| Region | Text |

# Approved Loan Types

- Personal Loan
- Home Loan
- Vehicle Loan

# Approved Employment Types

- Salaried
- Self-Employed
- Business Owner
- Retired

# Approved Loan Status

- Approved
- Pending
- Rejected

# Approved Payment Status

- Paid
- Partial
- Missed

# Approved Regions

- North
- South
- East
- West

# Approved Cities

- Hyderabad
- Bangalore
- Chennai
- Mumbai
- Pune
- Delhi
- Ahmedabad
- Kolkata
- Jaipur
- Lucknow
- Visakhapatnam
- Coimbatore
- Indore
- Nagpur
- Bhopal
- Surat
- Patna
- Kochi
- Vijayawada
- Mysore

# Data Generation Ranges

Customer Age:
18 to 75

Monthly Income:
15000 to 300000

Loan Amount:
50000 to 5000000

Interest Rate:
6.5 to 16.5

Loan Tenure:
12 to 360 Months

EMI Amount:
Calculated from Loan Amount and Tenure