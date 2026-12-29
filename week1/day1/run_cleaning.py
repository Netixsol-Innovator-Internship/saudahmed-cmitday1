import pandas as pd
from day1.clean_data import clean_dataset

# Load original dataset
df = pd.read_csv("day1/data/raw/sample.csv")

print("Original dataset:", df.shape)

# Apply cleaning functions
cleaned_df = clean_dataset(df)

print("Cleaned dataset:", cleaned_df.shape)

# Check invalid dates
print(
    "Invalid dates:",
    cleaned_df["created_at"].isna().sum()
)
print("Blank messages marked missing:", cleaned_df["text"].isna().sum())

# Save cleaned dataset
cleaned_df.to_csv(
    "day1/data/processed/clean.csv",
    index=False
)

print("Cleaned dataset saved successfully!")