from pathlib import Path

import jsonschema
import pytest

from src.order_validator import OrderValidator

pytestmark = pytest.mark.integration


@pytest.fixture
def validator() -> OrderValidator:
    return OrderValidator(Path("schemas/order_schema.json"))


def test_should_accept_valid_payload(validator: OrderValidator) -> None:
    valid_payload = {
        "orderId": "123e4567-e89b-12d3-a456-426614174000",
        "customerId": "CUST-100",
        "totalAmount": 99.99,
        "items": [{"productId": "P1", "quantity": 1}],
    }
    assert validator.is_valid(valid_payload) is True


def test_should_reject_missing_order_id(validator: OrderValidator) -> None:
    payload = {
        "customerId": "CUST-100",
        "totalAmount": 99.99,
        "items": [{"productId": "P1", "quantity": 1}],
    }
    with pytest.raises(jsonschema.ValidationError):
        validator.validate(payload)


def test_should_reject_malformed_uuid(validator: OrderValidator) -> None:
    payload = {
        "orderId": "not-a-valid-uuid",
        "customerId": "CUST-100",
        "totalAmount": 99.99,
        "items": [{"productId": "P1", "quantity": 1}],
    }
    with pytest.raises(jsonschema.ValidationError):
        validator.validate(payload)


def test_should_reject_negative_amount(validator: OrderValidator) -> None:
    payload = {
        "orderId": "123e4567-e89b-12d3-a456-426614174000",
        "customerId": "CUST-100",
        "totalAmount": -10.00,
        "items": [{"productId": "P1", "quantity": 1}],
    }
    with pytest.raises(jsonschema.ValidationError):
        validator.validate(payload)


def test_should_reject_empty_items_array(validator: OrderValidator) -> None:
    payload = {
        "orderId": "123e4567-e89b-12d3-a456-426614174000",
        "customerId": "CUST-100",
        "totalAmount": 99.99,
        "items": [],
    }
    with pytest.raises(jsonschema.ValidationError):
        validator.validate(payload)


def test_should_reject_zero_quantity(validator: OrderValidator) -> None:
    payload = {
        "orderId": "123e4567-e89b-12d3-a456-426614174000",
        "customerId": "CUST-100",
        "totalAmount": 99.99,
        "items": [{"productId": "P1", "quantity": 0}],
    }
    with pytest.raises(jsonschema.ValidationError):
        validator.validate(payload)
