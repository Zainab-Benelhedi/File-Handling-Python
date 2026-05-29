# part6_joining.py
import pandas as pd

# Step 1: Load the main dataset
main_df = pd.read_csv("data/cleaned_data.csv")

# Step 2: Load the mapping file
mapping_df = pd.read_csv("data/agency_codes.csv")

# Step 3: Merge datasets on the 'Agency' column
# Using a left join to keep all rows from the main dataset
merged_df = pd.merge(main_df, mapping_df, on="Agency", how="left")

# Step 4: Save the merged dataset
merged_df.to_csv("data/merged_data.csv", index=False)

print("Merged dataset saved as 'merged_data.csv' successfully!")
