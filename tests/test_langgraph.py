from app.agent.graph import build_graph


def main():

    graph = build_graph()

    initial_state = {
        "user_input": "Hello, how are you?",
        "assistant_response": ""
    }

    result = graph.invoke(initial_state)

    print("\nLangGraph Result:")
    print(result)


if __name__ == "__main__":
    main()