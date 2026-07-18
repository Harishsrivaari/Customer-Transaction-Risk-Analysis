
"""
Exploratory Data Analysis

This script analyzes customer transaction data
and generates statistical insights and visualizations.
"""




print("EDA file is running")

# Customer Transaction Risk Analysis
# Exploratory Data Analysis


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv(
    "../Dataset/clean_transactions.csv"
)


print("\n===== BASIC INFORMATION =====")


# Total transactions

print(
    "Total Transactions:",
    len(df)
)


# Total amount

print(
    "Total Transaction Amount:",
    round(df["amt"].sum(),2)
)


# Average transaction amount

print(
    "Average Transaction:",
    round(df["amt"].mean(),2)
)


# Unique customers

print(
    "Total Customers:",
    df["cc_num"].nunique()
)



print("\n===== FRAUD ANALYSIS =====")


fraud = df["risk_status"].value_counts()

print(fraud)


fraud_percentage = (
    df["is_fraud"].mean()*100
)

print(
    "Fraud Percentage:",
    round(fraud_percentage,2),
    "%"
)



print("\n===== TOP SPENDING CATEGORIES =====")


category = (
df.groupby("category")
["amt"]
.sum()
.sort_values(
ascending=False
)
)

print(category.head(10))



print("\n===== TOP CUSTOMERS =====")


customers = (
df.groupby("customer_name")
["amt"]
.sum()
.sort_values(
ascending=False
)
)


print(customers.head(10))



print("\nEDA Completed Successfully")


# ==============================
# DATA VISUALIZATION STARTS HERE
# ==============================


# Fraud Distribution Chart

plt.figure(figsize=(6,4))

sns.countplot(
    data=df,
    x="risk_status"
)

plt.title(
    "Fraud vs Normal Transactions"
)

plt.xlabel(
    "Risk Status"
)

plt.ylabel(
    "Transaction Count"
)

plt.savefig(
    "../Charts/fraud_distribution.png"
)

plt.close()


print("Charts Created Successfully")
# Top Spending Categories Chart

top_category = (
    df.groupby("category")
    ["amt"]
    .sum()
    .sort_values(
        ascending=False
    )
    .head(10)
)


plt.figure(figsize=(10,5))


top_category.plot(
    kind="bar"
)


plt.title(
    "Top 10 Spending Categories"
)

plt.xlabel(
    "Category"
)

plt.ylabel(
    "Total Amount"
)

plt.xticks(
    rotation=45
)

plt.tight_layout()


plt.savefig(
    "../Charts/top_categories.png"
)


plt.close()
# Monthly Transaction Trend


monthly = (
    df.groupby(
        "transaction_month"
    )
    ["amt"]
    .sum()
)


plt.figure(figsize=(8,4))


monthly.plot(
    kind="line",
    marker="o"
)


plt.title(
    "Monthly Transaction Trend"
)


plt.xlabel(
    "Month"
)


plt.ylabel(
    "Transaction Amount"
)


plt.tight_layout()


plt.savefig(
    "../Charts/monthly_transaction.png"
)


plt.close()


print(
    "All Charts Created Successfully"
)