
from app.agent.graph import build_graph


def main():
    graph = build_graph()

    questions = [
        "What is LangChain?",
        "Calculate 25 multiplied by 4",
        "What is 150 divided by 3?",
        "Explain Python decorators",
        "Calculate 45 plus 55"
    ]

    for question in questions:
        result = graph.invoke({
            "user_input": question,
            "assistant_response": "",
            "messages": []
        })

        print("\nUser:")
        print(question)

        print("\nAssistant:")
        print(result["messages"][-1].content)

        print("-" * 50)


if __name__ == "__main__":
    main()
