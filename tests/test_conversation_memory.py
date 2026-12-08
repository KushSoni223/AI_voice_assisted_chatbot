
from app.agent.graph import build_graph


def main():

    graph = build_graph()

    config = {
        "configurable": {
            "thread_id": "conversation_001"
        }
    }

    questions = [
        "My name is Alex.",
        "I am learning Python.",
        "What is my name?",
        "Which programming language am I learning?"
    ]

    for question in questions:

        print("\nUser:")
        print(question)

        result = graph.invoke(
            {
                "user_input": question,
                "assistant_response": "",
                "messages": []
            },
            config=config
        )

        print("\nAssistant:")
        print(result["messages"][-1].content)

        print("-" * 50)


if __name__ == "__main__":
    main()
