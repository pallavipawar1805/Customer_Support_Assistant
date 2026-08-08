import pandas as pd

# Load the dataset
df = pd.read_csv("data/raw/customer_support_tickets.csv")

print("=" * 60)
print("CUSTOMER SUPPORT DATA ANALYSIS")
print("=" * 60)

# -----------------------------
# Dataset Information
# -----------------------------
print("\nDataset Shape")
print(df.shape)

# -----------------------------
# Ticket Status
# -----------------------------
print("\nTicket Status Distribution")
print(df["Ticket Status"].value_counts())

# -----------------------------
# Ticket Priority
# -----------------------------
print("\nTicket Priority Distribution")
print(df["Ticket Priority"].value_counts())

# -----------------------------
# Ticket Type
# -----------------------------
print("\nTicket Type Distribution")
print(df["Ticket Type"].value_counts())

# -----------------------------
# Ticket Channel
# -----------------------------
print("\nTicket Channel Distribution")
print(df["Ticket Channel"].value_counts())

# -----------------------------
# Customer Gender
# -----------------------------
print("\nCustomer Gender Distribution")
print(df["Customer Gender"].value_counts())

# -----------------------------
# Top 10 Products
# -----------------------------
print("\nTop 10 Products")
print(df["Product Purchased"].value_counts().head(10))

# -----------------------------
# Missing Values
# -----------------------------
print("\nMissing Values")
print(df.isnull().sum())