from app.tools.calculator_tool import calculate


def main():
    expressions = [
        "25 * 4",
        "100 + 50",
        "100 / 5",
        "20 - 8"
    ]

    for expression in expressions:
        result = calculate(expression)

        print(f"Expression: {expression}")
        print(f"Result: {result}")
        print("-" * 30)


if __name__ == "__main__":
    main()