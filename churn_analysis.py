"""
PROJECT: Customer Churn Analysis

DESCRIPTION:
Analysis of customer churn patterns using the
Telco Customer Churn dataset.

TOOLS AND LIBRARIES:
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

OBJECTIVES:
- Explore and clean customer data
- Calculate customer churn and retention rates
- Identify factors associated with customer churn
- Visualize important findings
- Provide business recommendations

AUTHOR: Riddhi Tripathi.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("graphs", exist_ok=True)

# 1. Load the dataset
df = pd.read_csv("customer_churn.csv")

# 2. Display first 5 rows
print("First 5 Records:")
print(df.head())

# 3. Display last 5 rows
print("\nLast 5 Records:")
print(df.tail())

# 4. Check dataset shape
print("\nDataset Shape:")
print(df.shape)

# 5. Check column names
print("\nColumn Names:")
print(df.columns)

# 6. Check dataset information
print("\nDataset Information:")
df.info()

# 7. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 8. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 9. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 10. Check TotalCharges data type
print("\nTotalCharges Data Type:")
print(df["TotalCharges"].dtype)

# 11. Convert TotalCharges into numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# 12. Check missing values again
print("\nMissing Values After Conversion:")
print(df.isnull().sum())

# 13. Handle missing values
df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

# 14. Check final data types
print("\nUpdated Data Types:")
print(df.dtypes)

# 15. Save cleaned dataset
df.to_csv("cleaned_churn.csv", index=False)

print("\nData Cleaning Completed!")

# 16. CUSTOMER CHURN ANALYSIS

# Count customers who left and stayed
churn_count = df["Churn"].value_counts()

print("\nCustomer Churn Count:")
print(churn_count)

# Calculate churn percentage
total_customers = len(df)

churned_customers = (df["Churn"] == "Yes").sum()

churn_rate = (churned_customers / total_customers) * 100

print("\nTotal Customers:", total_customers)
print("Customers Who Left:", churned_customers)
print("Customer Churn Rate:", round(churn_rate, 2), "%")

# Calculate retained customers
retained_customers = (df["Churn"] == "No").sum()

retention_rate = (retained_customers / total_customers) * 100

print("Customers Retained:", retained_customers)
print("Customer Retention Rate:", round(retention_rate, 2), "%")

# Visualize churn count
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="Churn")

plt.title("Customer Churn Count")
plt.xlabel("Customer Churn")
plt.ylabel("Number of Customers")

plt.savefig("graphs/customer_churn_count.png", dpi=300, bbox_inches="tight")
plt.show()

# 17. CHURN BY CONTRACT TYPE

contract_churn = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Contract Type:")
print(contract_churn)

plt.figure(figsize=(8, 5))
contract_churn.plot(kind="bar")

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("graphs/churn_by_contract.png", dpi=300, bbox_inches="tight")
plt.show()

# 18. CHURN BY TENURE GROUP

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-72 Months"]
)

tenure_churn = df.groupby(
    "TenureGroup", observed=False
)["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Tenure:")
print(tenure_churn)

plt.figure(figsize=(8, 5))
tenure_churn.plot(kind="bar")

plt.title("Churn Rate by Customer Tenure")
plt.xlabel("Customer Tenure")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("graphs/churn_by_tenure.png", dpi=300, bbox_inches="tight")
plt.show()
# 19. CHURN BY PAYMENT METHOD

payment_churn = df.groupby("PaymentMethod")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Payment Method:")
print(payment_churn)

plt.figure(figsize=(10, 5))
payment_churn.plot(kind="bar")

plt.title("Churn Rate by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=30, ha="right")

plt.tight_layout()
plt.savefig("graphs/churn_by_payment_method.png", dpi=300, bbox_inches="tight")
plt.show()
# 20. CHURN BY INTERNET SERVICE

internet_churn = df.groupby("InternetService")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Internet Service:")
print(internet_churn)

plt.figure(figsize=(8, 5))
internet_churn.plot(kind="bar")

plt.title("Churn Rate by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_internet_service.png", dpi=300, bbox_inches="tight")
plt.show()
# 21. CHURN BY TECHNICAL SUPPORT

support_churn = df.groupby("TechSupport")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Technical Support:")
print(support_churn)

plt.figure(figsize=(8, 5))
support_churn.plot(kind="bar")

plt.title("Churn Rate by Technical Support")
plt.xlabel("Technical Support")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_technical_support.png", dpi=300, bbox_inches="tight")
plt.show()
# 22. MONTHLY CHARGES BY CHURN

monthly_charges = df.groupby("Churn")["MonthlyCharges"].mean()

print("\nAverage Monthly Charges by Churn:")
print(monthly_charges)

plt.figure(figsize=(7, 5))
monthly_charges.plot(kind="bar")

plt.title("Average Monthly Charges by Churn")
plt.xlabel("Customer Churn")
plt.ylabel("Average Monthly Charges")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/monthly_charges_by_churn.png", dpi=300, bbox_inches="tight")
plt.show()
# 23. CHURN BY ONLINE SECURITY

security_churn = df.groupby("OnlineSecurity")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Online Security:")
print(security_churn)

plt.figure(figsize=(8, 5))
security_churn.plot(kind="bar")

plt.title("Churn Rate by Online Security")
plt.xlabel("Online Security")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_online_security.png", dpi=300, bbox_inches="tight")
plt.show()
# 24. CHURN BY MONTHLY CHARGES GROUP

df["ChargeGroup"] = pd.cut(
    df["MonthlyCharges"],
    bins=[0, 35, 70, 100, 120],
    labels=["Low", "Medium", "High", "Very High"]
)

charge_churn = df.groupby(
    "ChargeGroup", observed=False
)["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Monthly Charges:")
print(charge_churn)

plt.figure(figsize=(8, 5))
charge_churn.plot(kind="bar")

plt.title("Churn Rate by Monthly Charges")
plt.xlabel("Monthly Charges Group")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_monthly_charges.png", dpi=300, bbox_inches="tight")
plt.show()
# 25. CHURN BY DEPENDENTS

dependent_churn = df.groupby("Dependents")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Dependents:")
print(dependent_churn)

plt.figure(figsize=(7, 5))
dependent_churn.plot(kind="bar")

plt.title("Churn Rate by Dependents")
plt.xlabel("Has Dependents")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_dependents.png", dpi=300, bbox_inches="tight")
plt.show()
# 26. CHURN BY PARTNER STATUS

partner_churn = df.groupby("Partner")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Partner Status:")
print(partner_churn)

plt.figure(figsize=(7, 5))
partner_churn.plot(kind="bar")

plt.title("Churn Rate by Partner Status")
plt.xlabel("Has Partner")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_partner.png", dpi=300, bbox_inches="tight")
plt.show()
# 27. CHURN BY SENIOR CITIZEN STATUS

senior_churn = df.groupby("SeniorCitizen")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

senior_churn.index = ["Non-Senior Citizen", "Senior Citizen"]

print("\nChurn Rate by Senior Citizen Status:")
print(senior_churn)

plt.figure(figsize=(7, 5))
senior_churn.plot(kind="bar")

plt.title("Churn Rate by Senior Citizen Status")
plt.xlabel("Customer Category")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_senior_citizen.png", dpi=300, bbox_inches="tight")
plt.show()

# 28. CHURN BY GENDER

gender_churn = df.groupby("gender")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Gender:")
print(gender_churn)

plt.figure(figsize=(7, 5))
gender_churn.plot(kind="bar")

plt.title("Churn Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_gender.png", dpi=300, bbox_inches="tight")
plt.show()
# 29. CHURN BY ONLINE BACKUP

backup_churn = df.groupby("OnlineBackup")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Online Backup:")
print(backup_churn)

plt.figure(figsize=(8, 5))
backup_churn.plot(kind="bar")

plt.title("Churn Rate by Online Backup")
plt.xlabel("Online Backup")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_online_backup.png", dpi=300, bbox_inches="tight")
plt.show()
# 30. CHURN BY DEVICE PROTECTION

device_churn = df.groupby("DeviceProtection")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Device Protection:")
print(device_churn)

plt.figure(figsize=(8, 5))
device_churn.plot(kind="bar")

plt.title("Churn Rate by Device Protection")
plt.xlabel("Device Protection")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_device_protection.png", dpi=300, bbox_inches="tight")
plt.show()
# 31. CHURN BY PAPERLESS BILLING

billing_churn = df.groupby("PaperlessBilling")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Paperless Billing:")
print(billing_churn)

plt.figure(figsize=(7, 5))
billing_churn.plot(kind="bar")

plt.title("Churn Rate by Paperless Billing")
plt.xlabel("Paperless Billing")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("graphs/churn_by_paperless_billing.png", dpi=300, bbox_inches="tight")
plt.show()
# 32. CHURN BY PHONE SERVICE

phone_churn = df.groupby("PhoneService")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nChurn Rate by Phone Service:")
print(phone_churn)

plt.figure(figsize=(7, 5))
phone_churn.plot(kind="bar")

plt.title("Churn Rate by Phone Service")
plt.xlabel("Phone Service")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("graphs/churn_by_phone_service.png", dpi=300, bbox_inches="tight")
plt.show()