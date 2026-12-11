import pytest

pytestmark = pytest.mark.unit


class Calculator:
    @staticmethod
    def calculate_discount(price: float, rate: float) -> float:
        if price < 0 or not (0.0 <= rate <= 1.0):
            raise ValueError("Invalid price or discount rate")
        return round(price * (1.0 - rate), 2)


@pytest.mark.unit
def test_calculator_applies_standard_discount() -> None:
    assert Calculator.calculate_discount(100.0, 0.20) == 80.0


@pytest.mark.unit
def test_calculator_raises_value_error_on_negative_price() -> None:
    with pytest.raises(ValueError, match="Invalid price or discount rate"):
        Calculator.calculate_discount(-50.0, 0.10)
