import pandas as pd

# Read only the first 50,000 rows
df = pd.read_csv('accepted_2007_to_2018Q4.csv', nrows=50000, low_memory=False)

print("SHAPE:", df.shape)
print("\nKEY COLUMNS FOR ANALYSIS:")
key_cols = ['loan_amnt', 'int_rate', 'annual_inc',
            'dti', 'loan_status', 'purpose', 'grade']
for col in key_cols:
    if col in df.columns:
        print(f"  {col}: {df[col].dtype}")
    else:
        print(f"  {col}: NOT FOUND")

print("\nLOAN STATUS DISTRIBUTION:")
print(df['loan_status'].value_counts().head(10))

print("\nMISSING IN KEY COLUMNS:")
print(df[key_cols].isnull().sum())
