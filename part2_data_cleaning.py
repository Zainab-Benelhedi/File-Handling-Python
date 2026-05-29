import pandas as pd

# Load dataset
df = pd.read_csv("data/data.csv")
# print(df.head())
df.info()
# Check for missing values
print("Missing values per column:")
print(df.isnull().sum())

# Replace missing numeric values with 0
num_cols = ["BasePay", "OvertimePay", "OtherPay", "Benefits", "TotalPay", "TotalPayBenefits"]

for col in num_cols:
    df[col] = (
        df[col]
        .replace('[\$,]', '', regex=True)  # remove $, comma from numbers
        .replace(['', 'Not Provided', 'not provided', 'NOT PROVIDED'], None)
        .astype(float)
        .fillna(0)
    )

# Remove duplicates
df = df.drop_duplicates()
df.info()

# Strip spaces from all text 
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x) # lambda is an anonymous function used inline instead of defining a separate function

# Normalize EmployeeName and JobTitle to uppercase
df["EmployeeName"] = df["EmployeeName"].str.upper()
df["JobTitle"] = df["JobTitle"].str.upper()

# Remove negative salaries (invalid data)
for col in num_cols:
    df.loc[df[col] < 0, col] = 0 # set negative values to 0

# Remove useless column "Notes" if present
if "Notes" in df.columns:
    df = df.drop(columns=["Notes"])

# Mark rows that originally had missing data
df["HadMissingData"] = df[num_cols].isnull().any(axis=1) # True if any of the numeric columns were originally missing

# Check for missing values
print("Missing values per column:")
print(df.isnull().sum())

# SAVE CLEANED FILE
df.to_csv("data/cleaned_data.csv", index=False) # do not save index column
print("Cleaning complete. File saved as cleaned_data.csv")
