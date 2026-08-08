# Store conversation history
conversation_history = []

# Store the last ticket discussed
last_ticket_id = None


def add_message(role: str, content: str):
    """
    Add a message to conversation history.
    """
    conversation_history.append({
        "role": role,
        "content": content
    })


def get_history():
    """
    Return conversation history.
    """
    return conversation_history


def clear_history():
    """
    Clear conversation history.
    """
    conversation_history.clear()


def set_last_ticket(ticket_id: int):
    """
    Remember the last ticket discussed.
    """
    global last_ticket_id
    last_ticket_id = ticket_id


def get_last_ticket():
    """
    Return the last ticket ID.
    """
    return last_ticket_id