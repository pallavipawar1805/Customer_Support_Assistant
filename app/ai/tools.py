from app.services.ticket_service import (
    get_all_tickets,
    get_ticket_by_id,
    get_tickets_by_status,
    get_tickets_by_priority,
    get_tickets_by_customer,
    search_tickets,
)


def tool_get_all_tickets():
    """
    Return all tickets.
    """
    return get_all_tickets().to_dict(orient="records")


def tool_get_ticket(ticket_id: int):
    """
    Return important ticket details by ticket ID.
    """

    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        return None

    return {
        "ticket_id": ticket["ticket_id"],
        "ticket_status": ticket["ticket_status"],
        "ticket_priority": ticket["ticket_priority"],
        "ticket_type": ticket["ticket_type"],
        "ticket_subject": ticket["ticket_subject"],
        "ticket_description": ticket["ticket_description"],
        "resolution": ticket["resolution"],
        "first_response_time": ticket["first_response_time"],
        "time_to_resolution": ticket["time_to_resolution"],
    }


def tool_get_tickets_by_status(status: str):
    """
    Return tickets by status.
    """
    return get_tickets_by_status(status)


def tool_get_tickets_by_priority(priority: str):
    """
    Return tickets by priority.
    """
    return get_tickets_by_priority(priority)


def tool_get_tickets_by_customer(customer_name: str):
    """
    Return tickets for a customer.
    """
    return get_tickets_by_customer(customer_name)


def tool_search_tickets(query: str):
    """
    Search tickets by keyword.
    """
    return search_tickets(query)