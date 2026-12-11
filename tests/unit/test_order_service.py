import pytest

from src.order_service import (
    Customer,
    OrderService,
    OrderStatus,
)

pytestmark = pytest.mark.unit


class DummyAuditLogger:
    def log(self, message: str) -> None:
        pass


class StubPaymentGateway:
    def __init__(self, should_succeed: bool) -> None:
        self.should_succeed = should_succeed

    def process_payment(self, customer_id: str, amount: float) -> bool:
        return self.should_succeed


class FakeCustomerRepository:
    def __init__(self) -> None:
        self.storage: dict[str, Customer] = {}

    def find_by_id(self, customer_id: str) -> Customer | None:
        return self.storage.get(customer_id)

    def save(self, customer: Customer) -> None:
        self.storage[customer.id] = customer


def test_should_process_order_successfully_for_standard_customer() -> None:
    repo = FakeCustomerRepository()
    repo.save(Customer(id="C1", name="Alice", is_vip=False))

    payment = StubPaymentGateway(should_succeed=True)
    logger = DummyAuditLogger()

    service = OrderService(repo, payment, logger)
    assert service.place_order("C1", 100.0) == OrderStatus.SUCCESS


def test_should_reject_order_when_payment_fails() -> None:
    repo = FakeCustomerRepository()
    repo.save(Customer(id="C2", name="Bob", is_vip=False))

    payment = StubPaymentGateway(should_succeed=False)
    logger = DummyAuditLogger()

    service = OrderService(repo, payment, logger)
    assert service.place_order("C2", 100.0) == OrderStatus.PAYMENT_REJECTED


def test_should_return_customer_not_found() -> None:
    repo = FakeCustomerRepository()
    service = OrderService(repo, StubPaymentGateway(True), DummyAuditLogger())
    assert service.place_order("UNKNOWN", 50.0) == OrderStatus.CUSTOMER_NOT_FOUND
