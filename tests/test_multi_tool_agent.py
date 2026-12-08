
from app.agent.graph import build_graph


def main():
    graph = build_graph()

    questions = [
        "What is LangChain?",
        "Calculate 25 multiplied by 4",
        "What is the current date and time?",
        "What time is it in London?",
        "Calculate 150 divided by 3"
    ]

    for question in questions:

        print("\nUser:")
        print(question)

        result = graph.invoke({
            "user_input": question,
            "assistant_response": "",
            "messages": []
        })

        final_message = result["messages"][-1]

        print("\nAssistant:")
        print(final_message.content)

        print("-" * 50)


if __name__ == "__main__":
    main()
