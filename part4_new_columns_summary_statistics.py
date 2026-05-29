import pandas as pd

# Load cleaned data
df_cleaned = pd.read_csv("data/cleaned_data.csv")

print("\n=== PART 4: NEW COLUMNS & SUMMARY STATISTICS ===")

###########################
# Create computed columns #
###########################
#Decoration for fun
print("=" * 80)
print("CREATE COMPUTED COLUMNS")
print("=" * 80)

# Create Is_Manager column
df_cleaned['Is_Manager'] = df_cleaned['JobTitle'].str.contains('MANAGER|CHIEF', case=False, na=False) # True if JobTitle contains 'MANAGER' or 'CHIEF'
# Check managers vs non-managers
print("Managers vs Non-Managers:")
print(df_cleaned['Is_Manager'].value_counts())
print(f"Percentage of managers: {(df_cleaned['Is_Manager'].sum() / len(df_cleaned) * 100).round(2)}%") #.sum gives only the number of cells having true

print("=" * 80)
print("CREATE ADDITIONAL COMPUTED COLUMNS")
print("=" * 80)

# Create total compensation (TotalPay + Benefits) column
df_cleaned['Total_Compensation'] = df_cleaned['TotalPay'] + df_cleaned['Benefits']

# Create overtime percentage of base pay column
df_cleaned['Overtime_Percentage'] = df_cleaned.apply(lambda row: (row['OvertimePay'] / row['BasePay'] * 100) if row['BasePay'] > 0 else 0, axis=1) #axis=1: Apply the function to each row → the lambda function receives a Series representing one complete row at a time

# Salary category column
def categorize_salary(total_pay):
    if total_pay < 50000:
        return 'Low'
    elif total_pay < 100000:
        return 'Medium'
    elif total_pay < 200000:
        return 'High'
    else:
        return 'Very High'

df_cleaned['Salary_Category'] = df_cleaned['TotalPay'].apply(categorize_salary)

print("New columns created:")
print(df_cleaned[['EmployeeName', 'JobTitle', 'Is_Manager', 'Total_Compensation', 
                   'Overtime_Percentage', 'Salary_Category']].head(10))

# Save updated dataframe
#df_cleaned.to_csv("data/cleaned_data_with_new_columns.csv", index=False)
print("File 'cleaned_data_with_new_columns.csv' created successfully.")

######################
# Summary statistics #
######################

# Summary statistics
print("=" * 80)
print("SUMMARY STATISTICS")
print("=" * 80)

# Average BasePay
avg_base_pay = df_cleaned['BasePay'].mean()
print(f"1. Average BasePay: ${avg_base_pay:,.2f}")

# Total number of employees
total_employees = len(df_cleaned)
print(f"2. Total number of employees: {total_employees:,}")

# Top 5 most common job titles
print("3. Top 5 most common job titles:")
top_titles_df = df_cleaned['JobTitle'].value_counts().head(5) # value_counts gives frequency of each unique value
print(top_titles_df)

# Additional statistics
print("\n" + "=" * 80)
print("ADDITIONAL STATISTICS")
print("=" * 80)

# Average TotalPay
avg_total_pay = df_cleaned['TotalPay'].mean()
print(f"4. Average TotalPay: ${avg_total_pay:,.2f}")

# Median TotalPay
median_total_pay = df_cleaned['TotalPay'].median()
print(f"5. Median TotalPay: ${median_total_pay:,.2f}")

# Total payroll cost
total_payroll = df_cleaned['TotalPayBenefits'].sum()
print(f"6. Total payroll cost (with benefits): ${total_payroll:,.2f}")

# Average overtime pay
avg_overtime = df_cleaned['OvertimePay'].mean()
print(f"7. Average OvertimePay: ${avg_overtime:,.2f}")

# Number of unique job titles
unique_titles = df_cleaned['JobTitle'].nunique()
print(f"8. Number of unique job titles: {unique_titles}")

# Salary range
min_pay = df_cleaned['TotalPay'].min()
max_pay = df_cleaned['TotalPay'].max()
print(f"9. Salary range: ${min_pay:,.2f} , ${max_pay:,.2f}")

# Years covered in dataset
years = df_cleaned['Year'].unique()
print(f"10. Years covered: {sorted(years)}")

# Statistics by salary category
print("\nEmployees by Salary Category:")
print(df_cleaned['Salary_Category'].value_counts())

# Manager vs Non-Manager average pay
print("\nAverage TotalPay by Management Status:")
print(df_cleaned.groupby('Is_Manager')['TotalPay'].mean().round(2))

# Descriptive statistics for numeric columns
print("\nDescriptive Statistics for Key Numeric Columns:")
print(df_cleaned[['BasePay', 'OvertimePay', 'TotalPay', 'Benefits']].describe())
