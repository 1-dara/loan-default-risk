import pandas as pd

# 1. Read the 50k sample
df = pd.read_csv('accepted_2007_to_2018Q4.csv', nrows=50000, low_memory=False)

# 2. Keep only the columns we need for the dashboard
cols = ['loan_amnt', 'int_rate', 'annual_inc', 'dti',
        'loan_status', 'purpose', 'grade', 'home_ownership', 'term']
df = df[cols]

# 3. Drop rows where we don't know the final outcome (Current, Late, etc.)
# We only keep loans that have a definitive ending.
valid_status = ['Fully Paid', 'Charged Off', 'Default']
df = df[df['loan_status'].isin(valid_status)]

# 4. Create the binary target: 1 = Default (Charged Off/Default), 0 = Paid (Fully Paid)
df['is_default'] = df['loan_status'].apply(
    lambda x: 1 if x in ['Charged Off', 'Default'] else 0)

# 5. Clean up the 'term' column (it has leading spaces)
df['term'] = df['term'].str.strip()

# 6. Drop any remaining missing values
df = df.dropna()

# 7. Save to a new CSV for Tableau
df.to_csv('cleaned_loan_data.csv', index=False)

print("--- CLEANING COMPLETE ---")
print(f"Original sampled rows: 50,000")
print(f"Rows after dropping in-progress loans: {len(df)}")
print(f"\nDefault Distribution:")
print(df['is_default'].value_counts())
print("\nFirst 2 rows:")
print(df.head(2))
