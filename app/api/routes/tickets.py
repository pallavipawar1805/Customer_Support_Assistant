from fastapi import APIRouter
from app.services.ticket_service import (
    get_all_tickets,
    get_ticket_by_id,
    get_tickets_by_status,
    get_tickets_by_priority,
    get_tickets_by_customer,    
    search_tickets
)


router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.get("/")
def read_all_tickets():
    df = get_all_tickets()
    return df.to_dict(orient="records")


@router.get("/status/{status}")
def read_tickets_by_status(status: str):
    return get_tickets_by_status(status)


@router.get("/priority/{priority}")
def read_tickets_by_priority(priority: str):
    return get_tickets_by_priority(priority)


@router.get("/customer/{customer_name}")
def read_tickets_by_customer(customer_name: str):
    return get_tickets_by_customer(customer_name)

@router.get("/search")
def search(query: str):
    return search_tickets(query)


@router.get("/{ticket_id}")
def read_ticket(ticket_id: int):
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        return {"message": "Ticket not found"}

    return ticket