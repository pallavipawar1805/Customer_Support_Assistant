import re
from google import genai

from app.config import GEMINI_API_KEY, GEMINI_MODEL
from app.ai.prompts import SYSTEM_PROMPT
from app.ai.tools import (
    tool_get_ticket,
    tool_get_tickets_by_status,
    tool_get_tickets_by_priority,
    tool_get_tickets_by_customer,
    tool_search_tickets,
)

from app.ai.memory import (
    add_message,
    get_history,
    set_last_ticket,
    get_last_ticket,
)

# Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

# Words that indicate a follow-up question
FOLLOW_UP_WORDS = [
    "status",
    "priority",
    "resolution",
    "subject",
    "description",
    "type",
    "customer",
    "email",
    "ticket",
    "issue",
    "problem",
    "details",
    "info",
    "information",
    "summary",
    "it",
    "its",
    "this",
    "that",
]

def build_history():
    """
    Return only the last 5 conversation messages.
    """
    history = get_history()[-5:]

    history_text = ""

    for chat in history:
        history_text += f"{chat['role'].capitalize()}: {chat['content']}\n"

    return history_text


def ask_gemini(prompt: str):
    """
    Send prompt to Gemini.
    """
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )

    return response.text


def chat_with_ai(message: str):

    add_message("user", message)

    history_text = build_history()

    last_ticket = get_last_ticket()

    match = re.search(r"\b\d+\b", message)

    # -------------------------------
    # Follow-up question
    # -------------------------------

    if (
        not match
        and last_ticket
        and any(word in message.lower() for word in FOLLOW_UP_WORDS) or len(message.split()) <= 3
    ):

        ticket = tool_get_ticket(last_ticket)

        if ticket:

            ticket_summary = f"""
Ticket ID: {ticket["ticket_id"]}
Status: {ticket["ticket_status"]}
Priority: {ticket["ticket_priority"]}
Type: {ticket["ticket_type"]}
Subject: {ticket["ticket_subject"]}
Description: {ticket["ticket_description"]}
Resolution: {ticket["resolution"] or "Not yet resolved"}
"""

            prompt = f"""
{SYSTEM_PROMPT}

Conversation:
{history_text}

Customer:
{message}

Ticket:
{ticket_summary}

Answer only using the ticket information.
"""

            try:

                answer = ask_gemini(prompt)

                add_message("assistant", answer)

                return answer

            except Exception as e:

                print("Gemini Error:", e)

                return (
                    "Sorry, the AI service is temporarily unavailable. "
                    "Please try again."
                )

    # -------------------------------
    # Ticket ID
    # -------------------------------

    if match:

        ticket_id = int(match.group())

        set_last_ticket(ticket_id)

        ticket = tool_get_ticket(ticket_id)

        if ticket is None:

            return f"Sorry, Ticket ID {ticket_id} was not found."

        ticket_summary = f"""
Ticket ID: {ticket["ticket_id"]}
Status: {ticket["ticket_status"]}
Priority: {ticket["ticket_priority"]}
Type: {ticket["ticket_type"]}
Subject: {ticket["ticket_subject"]}
Description: {ticket["ticket_description"]}
Resolution: {ticket["resolution"] or "Not yet resolved"}
"""

        prompt = f"""
{SYSTEM_PROMPT}

Conversation:
{history_text}

Customer:
{message}

Ticket:
{ticket_summary}

Answer only using the ticket information.
"""

        try:

            answer = ask_gemini(prompt)

            add_message("assistant", answer)

            return answer

        except Exception as e:

            print("Gemini Error:", e)

            return (
                "Sorry, the AI service is temporarily unavailable. "
                "Please try again."
            )

    # -------------------------------
    # General conversation
    # -------------------------------

    prompt = f"""
{SYSTEM_PROMPT}

Conversation:
{history_text}

Customer:
{message}
"""

    try:

        answer = ask_gemini(prompt)

        add_message("assistant", answer)

        return answer

    except Exception as e:

        print("Gemini Error:", e)

        return (
            "Sorry, the AI service is temporarily unavailable. "
            "Please try again."
        )