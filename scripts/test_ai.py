from app.ai.agent import chat_with_ai

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    answer = chat_with_ai(question)

    print("\nAI:", answer)