
import ast
import operator

from langchain_core.tools import tool


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def evaluate_expression(expression: str):
    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp):
            operation = OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported mathematical operation")

            return operation(
                evaluate(node.left),
                evaluate(node.right)
            )

        raise ValueError("Invalid mathematical expression")

    return evaluate(tree)


@tool
def calculator_tool(expression: str) -> str:
    """Perform basic arithmetic calculations."""

    try:
        result = evaluate_expression(expression)
        return str(result)

    except Exception:
        return "Unable to calculate this expression."
