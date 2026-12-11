from dataclasses import dataclass
from enum import Enum
from typing import Protocol


class OrderStatus(Enum):
    SUCCESS = "Success"
    CUSTOMER_NOT_FOUND = "CustomerNotFound"
    PAYMENT_REJECTED = "PaymentRejected"


@dataclass
class Customer:
    id: str
    name: str
    is_vip: bool = False


class IAuditLogger(Protocol):
    def log(self, message: str) -> None: ...


class IPaymentGateway(Protocol):
    def process_payment(self, customer_id: str, amount: float) -> bool: ...


class ICustomerRepository(Protocol):
    def find_by_id(self, customer_id: str) -> Customer | None: ...
    def save(self, customer: Customer) -> None: ...


class OrderService:
    def __init__(
        self,
        repo: ICustomerRepository,
        payment: IPaymentGateway,
        logger: IAuditLogger,
    ) -> None:
        self.repo = repo
        self.payment = payment
        self.logger = logger

    def place_order(self, customer_id: str, base_amount: float) -> OrderStatus:
        self.logger.log(f"Placing order for customer: {customer_id}")

        customer = self.repo.find_by_id(customer_id)
        if not customer:
            self.logger.log(f"Customer not found: {customer_id}")
            return OrderStatus.CUSTOMER_NOT_FOUND

        final_amount = base_amount * 0.85 if customer.is_vip else base_amount

        if not self.payment.process_payment(customer_id, final_amount):
            self.logger.log(f"Payment rejected for: {customer_id}")
            return OrderStatus.PAYMENT_REJECTED

        self.logger.log(f"Order successful for: {customer_id}")
        return OrderStatus.SUCCESS
