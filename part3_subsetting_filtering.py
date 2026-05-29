import pandas as pd

# Load cleaned data
df = pd.read_csv("data/cleaned_data.csv")

print("\n=== PART 3: SUBSETTING & FILTERING ===")

# High earners (90th percentile threshold = professional)
threshold = df["TotalPay"].quantile(0.90) # quantile function gives the value below which a given percentage of observations fall
high_earners_df = df[df["TotalPay"] >= threshold]
high_earners_df.to_csv("data/high_earners.csv", index=False)
print(f"High earners threshold (90th percentile): {threshold:.2f}")
print(f"Saved: high_earners.csv ({len(high_earners_df)} rows)")

# Employees from the year 2013
year_2013_df = df[df["Year"] == 2013]
year_2013_df.to_csv("data/employees_2013.csv", index=False)
print(f"Saved: employees_2013.csv ({len(year_2013_df)} rows)")

# JobTitle contains 'POLICE'
police_df = df[df["JobTitle"].str.contains("POLICE", na=False)]
police_df.to_csv("data/police_titles.csv", index=False)
print(f"Saved: police_titles.csv ({len(police_df)} rows)")

# Employees with 0 BasePay (possible volunteers, errors, or special cases)
zero_base_df = df[df["BasePay"] == 0]
zero_base_df.to_csv("data/zero_basepay.csv", index=False)
print(f"Saved: zero_basepay.csv ({len(zero_base_df)} rows)")

# Employees where Overtime > BasePay (interesting insight)
overtime_heavy_df = df[df["OvertimePay"] > df["BasePay"]]
overtime_heavy_df.to_csv("data/overtime_heavy.csv", index=False)
print(f"Saved: overtime_heavy.csv ({len(overtime_heavy_df)} rows)")

# Titles that contain 'MANAGER'
managers = df[df["JobTitle"].str.contains("MANAGER", na=False)]
managers.to_csv("data/managers.csv", index=False)
print(f"Saved: managers.csv ({len(managers)} rows)")

print("\nSubsetting complete.")