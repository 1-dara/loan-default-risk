# Finance Capstone: Loan Default Risk Analysis

**Tools:** Python (pandas, SciPy), Tableau Public  
**Dataset:** [Lending Club Loan Data (Kaggle)](https://www.kaggle.com/datasets/wordsforthewise/lending-club)

## The Business Problem
A peer-to-peer lending platform needs to understand which types of loans are most likely to default. By identifying high-risk loan purposes and borrower profiles, the platform can adjust interest rates, tighten lending criteria, and protect investor capital.

## Data Cleaning (Python)
- Sampled 50,000 loans from the full 1.5 GB Lending Club dataset to keep the file manageable.
- Dropped all loans with an unresolved status (Current, Late, In Grace Period) to focus only on loans with a definitive outcome.
- Created a binary target `is_default`: 1 for "Charged Off" or "Default", 0 for "Fully Paid".
- Final sample: 44,005 loans with a 20.5% default rate.

## Statistical Analysis (A/B Test & P&L)
- Ran a **chi-square test** to compare default rates across loan grades (Grade A vs Grade G).
- Result: **p < 0.001**, confirming that default rates differ significantly by grade (Grade A at 5.28% vs Grade G at 56.54%, combining both terms).
- Calculated **P&L metrics** by grade: loan volume, default rate, estimated interest revenue, and profit margin.
- Found that **Grade C generated the highest estimated interest revenue** ($16.7M), while Grade G generated only $391k. Grade G is both high-risk and low-volume.
- **Important nuance:** Grade G has the highest default rate (56.5%) but also the highest estimated profit margin (11.9%) because interest rates are high. The question is whether the high margin compensates for the risk.

## Dashboard (Tableau)
[View the Live Tableau Dashboard Here](https://public.tableau.com/app/profile/irene.peter.okon/viz/FinanceLoanDefaultRisk/Dashboard1)

The dashboard contains three visual components:
1. **Loan Volume by Purpose (Stacked Bar):** Debt consolidation dominates total loan volume ($284.8M), followed by credit cards ($134.4M). The stacked dark segments reveal how much of each purpose's volume has defaulted.
2. **Risk Matrix: Grade vs Term (Heatmap):** Default rates climb sharply from Grade A (5.1% for 36 months) to Grade G (54.5% for 36 months). The 60-month term consistently shows higher default rates than the 36-month term across all grades.
3. **Loan Status Composition (Pie):** 22.36% of total loan volume ended in default — a massive capital risk for the lender.

## Business Recommendation
1. **Investigate Grade G pricing:** Grade G has the highest default rate (56.5%) but also the highest estimated profit margin (11.9%) because interest rates are high. The question is whether the high margin compensates for the risk. Recommend a full risk-adjusted return analysis before deciding whether to tighten or keep.
2. **Reassess 60-month terms:** They default at nearly double the rate of 36-month loans across every grade.
3. **Re-evaluate debt consolidation pricing:** It's the largest category by volume but also carries significant default risk. Risk-based pricing adjustments should be considered.
4. **Next steps:** Incorporate annual income and DTI into a predictive model to flag high-risk applicants before approval.