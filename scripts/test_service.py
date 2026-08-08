from app.services.ticket_service import get_tickets_by_customer

tickets = get_tickets_by_customer("Jessica")

print(f"Total Tickets Found: {len(tickets)}")

print("\nFirst 2 Results:\n")

for ticket in tickets[:2]:
    print(ticket)