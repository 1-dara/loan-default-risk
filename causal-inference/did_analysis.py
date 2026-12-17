import pandas as pd
import statsmodels.formula.api as smf

# Load the cleaned loan data
df = pd.read_csv('../cleaned_loan_data.csv')

# 1. Define the treatment variable: 60-month term = 1, 36-month term = 0
df['treatment'] = (df['term'] == '60 months').astype(int)

# 2. Run the regression: is_default ~ treatment + grade
# Controlling for grade means we compare 60-month vs 36-month loans within the same grade
model = smf.ols(
    formula='is_default ~ treatment + C(grade)',
    data=df
).fit()

print(model.summary())
print("\n--- Key Result ---")
print(
    f"Treatment coefficient (60-month vs 36-month): {model.params['treatment']:.4f}")
print(f"P-value: {model.pvalues['treatment']:.4f}")
