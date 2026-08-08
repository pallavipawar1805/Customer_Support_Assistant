from app.ai.agent import chat_with_ai


def handle_user_query(user_message: str):
    """
    Entry point for chatbot requests.
    """

    return chat_with_ai(user_message)