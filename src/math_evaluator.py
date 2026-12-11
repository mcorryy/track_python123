import ast
import operator
from typing import Any

OPERATORS: dict[type, Any] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def evaluate(expression: str) -> float:
    if not expression or not expression.strip():
        raise ValueError("Expression cannot be empty")

    try:
        parsed = ast.parse(expression, mode="eval")
    except SyntaxError as e:
        raise ValueError(f"Syntax error: {e}") from e

    def _eval_node(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return _eval_node(node.body)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        elif isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type not in OPERATORS:
                raise ValueError(f"Unsupported operator: {op_type}")
            left = _eval_node(node.left)
            right = _eval_node(node.right)
            if op_type is ast.Div and right == 0.0:
                raise ValueError("Division by zero")
            return float(OPERATORS[op_type](left, right))
        raise ValueError(f"Unsupported expression node: {type(node)}")

    return _eval_node(parsed)
