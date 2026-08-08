import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/customer_support_tickets.csv")

print("=" * 60)
print("DATA VALIDATION")
print("=" * 60)

# -------------------------------
# 1. Unique Ticket IDs
# -------------------------------
print("\n1. Ticket ID Validation")

duplicates = df["Ticket ID"].duplicated().sum()

print(f"Duplicate Ticket IDs: {duplicates}")

# -------------------------------
# 2. Customer Age Validation
# -------------------------------
print("\n2. Customer Age Validation")

invalid_age = df[(df["Customer Age"] < 18) | (df["Customer Age"] > 100)]

print(f"Invalid Ages: {len(invalid_age)}")

# -------------------------------
# 3. Email Validation
# -------------------------------
print("\n3. Email Validation")

invalid_email = df[
    ~df["Customer Email"].str.contains("@", na=False)
]

print(f"Invalid Emails: {len(invalid_email)}")

# -------------------------------
# 4. Closed Tickets
# -------------------------------
print("\n4. Closed Ticket Validation")

closed = df[df["Ticket Status"] == "Closed"]

missing_resolution = closed["Resolution"].isnull().sum()

print(f"Closed Tickets: {len(closed)}")
print(f"Closed Tickets without Resolution: {missing_resolution}")

# -------------------------------
# 5. Open Tickets
# -------------------------------
print("\n5. Open Ticket Validation")

open_tickets = df[df["Ticket Status"] == "Open"]

filled_resolution = open_tickets["Resolution"].notnull().sum()

print(f"Open Tickets: {len(open_tickets)}")
print(f"Open Tickets having Resolution: {filled_resolution}")

# -------------------------------
# 6. Satisfaction Rating
# -------------------------------
print("\n6. Customer Satisfaction Rating")

invalid_rating = df[
    (df["Customer Satisfaction Rating"] < 1) |
    (df["Customer Satisfaction Rating"] > 5)
]

print(f"Invalid Ratings: {len(invalid_rating)}")