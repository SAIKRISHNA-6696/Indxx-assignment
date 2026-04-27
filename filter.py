import pandas as pd

# Load your dataset
df = pd.read_csv("stock_mega_masterlist_202604261437.csv")

# Convert relevant columns to lowercase for case-insensitive matching
cols_to_check = ["macro", "sector", "industry", "basic_industry"]
for col in cols_to_check:
    df[col] = df[col].astype(str).str.lower()

# Filter rows:
# 1. Keep rows where 'auto' appears in any of the specified columns
# 2. Keep only rows where active == True
filtered_df = df[
    (
        df["macro"].str.contains("auto", na=False) |
        df["sector"].str.contains("auto", na=False) |
        df["industry"].str.contains("auto", na=False) |
        df["basic_industry"].str.contains("auto", na=False)
    )
    &
    (df["active"] == True)
]

# Select only required columns
result = filtered_df[["symbol", "name", "macro", "sector", "industry", "basic_industry"]]

# Save to new CSV
result.to_csv("filtered_auto_stocks.csv", index=False)

print("Filtered file saved as 'filtered_auto_stocks.csv'")