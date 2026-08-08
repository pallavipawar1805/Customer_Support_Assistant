import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed/customer_support_tickets_clean.csv")

# -----------------------------
# Load dataset only once
# -----------------------------
df = pd.read_csv(DATA_PATH)

# Replace NaN with None only once
df = df.astype(object)
df = df.where(pd.notnull(df), None)


def load_tickets():
    """
    Return the already loaded dataset.
    """
    return df


def get_all_tickets():
    """
    Return all tickets.
    """
    return df


def get_ticket_by_id(ticket_id: int):
    """
    Return a single ticket by Ticket ID.
    """
    ticket = df[df["ticket_id"] == ticket_id]

    if ticket.empty:
        return None

    return ticket.iloc[0].to_dict()


def get_tickets_by_status(status: str):
    """
    Return tickets with the given status.
    """
    result = df[
        df["ticket_status"].str.lower() == status.lower()
    ]

    return {
        "count": len(result),
        "tickets": result[
            [
                "ticket_id",
                "customer_name",
                "ticket_subject",
                "ticket_status",
                "ticket_priority",
                "ticket_type",
                "resolution",
            ]
        ].head(5).to_dict(orient="records"),
    }


def get_tickets_by_priority(priority: str):
    """
    Return tickets with the given priority.
    """
    result = df[
        df["ticket_priority"].str.lower() == priority.lower()
    ]

    return {
        "count": len(result),
        "tickets": result[
            [
                "ticket_id",
                "customer_name",
                "ticket_subject",
                "ticket_status",
                "ticket_priority",
                "ticket_type",
                "resolution",
            ]
        ].head(5).to_dict(orient="records"),
    }


def get_tickets_by_customer(customer_name: str):
    """
    Return tickets for a customer.
    """
    result = df[
        df["customer_name"].str.contains(
            customer_name,
            case=False,
            na=False,
        )
    ]

    return {
        "count": len(result),
        "tickets": result[
            [
                "ticket_id",
                "customer_name",
                "ticket_subject",
                "ticket_status",
                "ticket_priority",
                "ticket_type",
                "resolution",
            ]
        ].head(5).to_dict(orient="records"),
    }


def search_tickets(query: str):
    """
    Search tickets by keyword.
    Searches customer name, subject,
    description and product.
    """
    query = query.lower()

    result = df[
        df["customer_name"].str.lower().str.contains(query, na=False)
        | df["ticket_subject"].str.lower().str.contains(query, na=False)
        | df["ticket_description"].str.lower().str.contains(query, na=False)
        | df["product_purchased"].str.lower().str.contains(query, na=False)
    ]

    return {
        "count": len(result),
        "tickets": result[
            [
                "ticket_id",
                "customer_name",
                "ticket_subject",
                "ticket_status",
                "ticket_priority",
                "ticket_type",
                "resolution",
            ]
        ].head(5).to_dict(orient="records"),
    }