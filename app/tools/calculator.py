
import ast
import operator

from langchain.tools import tool


# Only allow basic mathematical operators.
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluate(node):
    if isinstance(node, ast.Expression):
        return evaluate(node.body)

    # Numbers only (not strings or booleans).
    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")

        return node.value

    # Handle +number and -number.
    if isinstance(node, ast.UnaryOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator.")

        return operation(evaluate(node.operand))

    # Handle number + number, number * number, etc.
    if isinstance(node, ast.BinOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator.")

        left = evaluate(node.left)
        right = evaluate(node.right)

        # Prevent excessively large exponent calculations.
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large.")

        result = operation(left, right)

        if abs(result) > 1e100:
            raise ValueError("Result is too large.")

        return result

    raise ValueError("Invalid mathematical expression.")


@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression.
    Use this tool for arithmetic such as addition, subtraction,
    multiplication, division, and powers.
    """

    try:
        if len(expression) > 200:
            return "Error: Expression is too long."

        tree = ast.parse(expression, mode="eval")
        result = evaluate(tree)

        return str(result)

    except (ValueError, TypeError, ZeroDivisionError, OverflowError, SyntaxError) as error:
        return f"Calculation error: {error}"
