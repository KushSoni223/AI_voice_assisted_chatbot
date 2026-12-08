
from app.agent.graph import build_graph


def main():
    graph = build_graph()

    questions = [
        "What is LangChain?",
        "Calculate 25 multiplied by 4",
        "Explain Python decorators",
        "What is 100 plus 50?",
        "Calculate 100 divided by 5",
        "What is 20 minus 8?"
    ]

    for question in questions:
        result = graph.invoke({
            "user_input": question,
            "assistant_response": ""
        })

        print("\nUser:")
        print(question)

        print("\nAssistant:")
        print(result["assistant_response"])

        print("-" * 50)


if __name__ == "__main__":
    main()
