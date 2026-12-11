class InsufficientFundsException(Exception):  # noqa: N818
    """Raised when an account balance cannot cover requested withdrawal."""

    pass


class BankAccount:
    def __init__(self, account_number: str, initial_balance: float = 0.0) -> None:
        if initial_balance < 0.0:
            raise ValueError("Initial balance cannot be negative")
        self.account_number = account_number
        self.balance = float(initial_balance)

    def deposit(self, amount: float) -> None:
        if amount <= 0.0:
            raise ValueError("Deposit amount must be strictly positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0.0:
            raise ValueError("Withdrawal amount must be strictly positive")
        if amount > self.balance:
            raise InsufficientFundsException(
                f"Insufficient funds: balance {self.balance:.2f} < requested {amount:.2f}"
            )
        self.balance -= amount

    def transfer_to(self, destination: "BankAccount", amount: float) -> None:
        if self is destination:
            raise ValueError("Self-transfers are not permitted")
        # Validation in withdraw() prevents state corruption on failure
        self.withdraw(amount)
        destination.deposit(amount)
