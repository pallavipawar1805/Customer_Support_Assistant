import pandas as pd
from pathlib import Path

# --------------------------------------------------
# File Paths
# --------------------------------------------------
RAW_DATA_PATH = Path("data/raw/customer_support_tickets.csv")
PROCESSED_DATA_PATH = Path("data/processed/customer_support_tickets_clean.csv")

print("=" * 60)
print("CUSTOMER SUPPORT DATA CLEANING")
print("=" * 60)

# --------------------------------------------------
# Read Raw Dataset
# --------------------------------------------------
df = pd.read_csv(RAW_DATA_PATH)

print(f"\nLoaded dataset with {df.shape[0]} rows and {df.shape[1]} columns.")

# --------------------------------------------------
# Standardize Column Names
# --------------------------------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("✓ Column names standardized")

# --------------------------------------------------
# Convert Date Columns
# --------------------------------------------------
date_columns = [
    "date_of_purchase",
    "first_response_time",
    "time_to_resolution"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

print("✓ Date columns converted to datetime")

# --------------------------------------------------
# Remove Duplicate Records
# --------------------------------------------------
rows_before = len(df)

df = df.drop_duplicates()

rows_after = len(df)

print(f"✓ Removed {rows_before - rows_after} duplicate rows")

# --------------------------------------------------
# Save Processed Dataset
# --------------------------------------------------
PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(PROCESSED_DATA_PATH, index=False)

print(f"✓ Processed dataset saved to:")
print(f"  {PROCESSED_DATA_PATH}")

print("\nCleaning completed successfully!")

print("\nFinal Dataset Shape:")
print(df.shape)