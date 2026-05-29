import pandas as pd

# Load cleaned data
df_cleaned_new_col = pd.read_csv("data/cleaned_data_with_new_columns.csv")

print("\n=== PART 5: GROUPING & AGGREGATION ===")

#################################
#   Grouping and aggregation    #
#################################
print("=" * 80)
print("GROUPING & AGGREGATION")
print("=" * 80)

# Average TotalPay per Year
avg_pay_by_year = df_cleaned_new_col.groupby('Year')['TotalPay'].mean().round(2)
print("\nAverage TotalPay per Year:")
print(avg_pay_by_year)
print("Year-over-year change:")
for year in sorted(df_cleaned_new_col['Year'].unique())[1:]:#start from index 1 not index 0, to compare each one with its previous
    prev_year = year - 1
    if prev_year in avg_pay_by_year.index:
        change = avg_pay_by_year[year] - avg_pay_by_year[prev_year]
        pct_change = (change / avg_pay_by_year[prev_year] * 100).round(2)
        print(f"{prev_year} to {year}: ${change:,.2f} ({pct_change:+.2f}%)")


# Employee count per Year
employees_by_year = df_cleaned_new_col.groupby('Year').size()
print("\nNumber of employees per Year:")
print(employees_by_year)

# Multiple aggregations by Year
year_analysis = df_cleaned_new_col.groupby('Year').agg({
    'TotalPay': ['mean', 'median', 'sum', 'count'],
    'BasePay': ['mean', 'median'],
    'OvertimePay': 'mean',
    'Benefits': 'mean'
}).round(2)
print("\nComprehensive Analysis by Year:")
print(year_analysis)

# Analysis by Job Title (top 10 titles)
top_10_titles = df_cleaned_new_col['JobTitle'].value_counts().head(10).index
job_analysis = df_cleaned_new_col[df_cleaned_new_col['JobTitle'].isin(top_10_titles)].groupby('JobTitle').agg({
    'TotalPay': ['mean', 'count'],
    'BasePay': 'mean',
    'OvertimePay': 'mean'
}).round(2)
print("\nAnalysis of Top 10 Most Common Job Titles:")
print(job_analysis.sort_values(('TotalPay', 'mean'), ascending=False))

# Analysis by Agency (if multiple agencies exist)
if df_cleaned_new_col['Agency'].nunique() > 1:
    agency_analysis = df_cleaned_new_col.groupby('Agency').agg({
        'TotalPay': ['mean', 'count'],
        'BasePay': 'mean',
        'OvertimePay': 'sum'
    }).round(2)
    print("\nAnalysis by Agency:")
    print(agency_analysis)
else:
    print("\nOnly one agency in dataset:", df_cleaned_new_col['Agency'].unique()[0])


# Analysis by Management Status
manager_analysis = df_cleaned_new_col.groupby('Is_Manager').agg({
    'TotalPay': ['mean', 'median', 'count'],
    'BasePay': 'mean',
    'OvertimePay': 'mean',
    'Benefits': 'mean'
}).round(2)
print("\nAnalysis by Management Status:")
print(manager_analysis)

# Analysis by Salary Category
category_analysis = df_cleaned_new_col.groupby('Salary_Category').agg({
    'TotalPay': ['mean', 'min', 'max', 'count'],
    'BasePay': 'mean'
}).round(2)
print("\nAnalysis by Salary Category:")
print(category_analysis.sort_values(('BasePay', 'mean')))
