
from app.services.assistant_service import AssistantService


def main():

    assistant = AssistantService()

    questions = [
        "What is artificial intelligence?",
        "What can you help me with?",
        "Explain Python in simple words."
    ]

    for question in questions:

        print("\nUser:")
        print(question)

        response = assistant.get_response(question)

        print("\nAssistant:")
        print(response)

        print("-" * 50)


if __name__ == "__main__":
    main()
