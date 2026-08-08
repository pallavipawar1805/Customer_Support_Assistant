from app.ai.chat import handle_user_query


while True:

    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    response = handle_user_query(user_input)

    print("\nAI:", response)