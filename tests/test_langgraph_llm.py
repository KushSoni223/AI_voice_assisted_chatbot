from app.agent.graph import build_graph


def main():

    graph = build_graph()

    questions = [
        "What is LangGraph?",
        "What is the difference between AI and machine learning?",
        "Explain Python decorators in simple words."
    ]

    for question in questions:

        initial_state = {
            "user_input": question,
            "assistant_response": ""
        }

        result = graph.invoke(initial_state)

        print("\nUser:")
        print(result["user_input"])

        print("\nAssistant:")
        print(result["assistant_response"])

        print("-" * 50)


if __name__ == "__main__":
    main()