import pandas as pd
from scipy import stats

# Load the cleaned loan data
df = pd.read_csv('../cleaned_loan_data.csv')

# 1. Compare default rates: Grade A vs Grade G
grade_a = df[df['grade'] == 'A']
grade_g = df[df['grade'] == 'G']

print("Grade A count:", len(grade_a))
print("Grade G count:", len(grade_g))
print("Grade A default rate:", grade_a['is_default'].mean())
print("Grade G default rate:", grade_g['is_default'].mean())

# 2. Chi-square test: is the difference statistically significant?
contingency = pd.crosstab(df['grade'], df['is_default'])
chi2, p, dof, expected = stats.chi2_contingency(contingency)

print(f"\nChi-square statistic: {chi2:.2f}")
print(f"P-value: {p:.10f}")
print("Significant difference?", p < 0.05)

# 3. P&L metrics by grade
df['profit_estimate'] = df['loan_amnt'] * \
    df['int_rate'] / 100 * (1 - df['is_default'])
summary = df.groupby('grade').agg(
    total_loan_volume=('loan_amnt', 'sum'),
    default_rate=('is_default', 'mean'),
    estimated_interest_revenue=('profit_estimate', 'sum')
).sort_index()

summary['profit_margin'] = summary['estimated_interest_revenue'] / \
    summary['total_loan_volume']
print("\nP&L summary by grade:")
print(summary[['total_loan_volume', 'default_rate',
      'estimated_interest_revenue', 'profit_margin']])
