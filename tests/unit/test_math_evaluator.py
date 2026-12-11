import pytest

from src.math_evaluator import evaluate

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 3", 5.0),
        ("10 - 4", 6.0),
        ("3 * 4", 12.0),
        ("12 / 3", 4.0),
        ("2 + 3 * 4", 14.0),
        ("(2 + 3) * 4", 20.0),
        ("10 / 2 - 3", 2.0),
        ("10 - 2 * 3", 4.0),
        ("(10 - 2) * 3", 24.0),
        ("100 / (5 * 2)", 10.0),
        ("7   +   8", 15.0),
        ("2 * 3 + 4 * 5", 26.0),
        ("(1 + 2) * (3 + 4)", 21.0),
        ("50 - (10 + (5 * 2))", 30.0),
        ("((2 + 2))", 4.0),
    ],
)
def test_should_evaluate_valid_formulas(expression: str, expected: float) -> None:
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize(
    "invalid_expression",
    [
        "10 / 0",
        "(2 + 3",
        "2 + 3)",
        "2 + * 3",
        "abc + 2",
    ],
)
def test_should_raise_value_error_on_invalid_formulas(invalid_expression: str) -> None:
    with pytest.raises(
        ValueError,
        match=(
            r"(Expression cannot be empty|Syntax error|"
            r"Unsupported operator|Division by zero|Unsupported expression node)"
        ),
    ):
        evaluate(invalid_expression)
