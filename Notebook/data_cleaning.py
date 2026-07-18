"""
Customer Transaction Risk Analysis

Author: Harish Srivaari M

Description:
This script performs data cleaning on the customer transaction dataset
before loading it into Power BI.

Steps:
1. Import dataset
2. Handle missing values
3. Remove duplicates
4. Convert data types
5. Feature engineering
6. Export cleaned dataset
"""

import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv("../Dataset/transactions.csv")

print("Before Cleaning:")
print(df.shape)


# Remove unwanted columns

df.drop(
    columns=[
        "Unnamed: 0",
        "street",
        "zip",
        "lat",
        "long",
        "unix_time",
        "merch_lat",
        "merch_long",
        "merch_zipcode"
    ],
    inplace=True
)


# Check missing values

print("\nMissing Values:")
print(df.isnull().sum())


# Remove duplicates

df.drop_duplicates(inplace=True)


# Convert date

df["trans_date_trans_time"] = pd.to_datetime(
    df["trans_date_trans_time"]
)

df["dob"] = pd.to_datetime(df["dob"])


# Create new columns

df["transaction_month"] = (
    df["trans_date_trans_time"].dt.month
)

df["transaction_year"] = (
    df["trans_date_trans_time"].dt.year
)


df["age"] = 2026 - df["dob"].dt.year


# Fraud status

df["risk_status"] = np.where(
    df["is_fraud"] == 1,
    "High Risk",
    "Normal"
)


# Create full customer name

df["customer_name"] = (
    df["first"] + " " + df["last"]
)


# Create amount category

df["amount_category"] = np.where(
    df["amt"] > 1000,
    "High Value",
    "Regular"
)


# Save cleaned data

df.to_csv(
    "../Dataset/clean_transactions.csv",
    index=False
)


print("\nAfter Cleaning:")
print(df.shape)

print("\nCleaning Completed Successfully")


print("\nAfter Cleaning:")
print(df.shape)

print("\nCleaning Completed Successfully")