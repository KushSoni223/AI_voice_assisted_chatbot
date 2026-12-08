
from app.llm.model import get_llm


def main():

    model = get_llm()

    response = model.invoke(
        "Explain what an AI voice assistant is in simple words."
    )

    print("\nGemini Response:")
    print(response.content)


if __name__ == "__main__":
    main()
