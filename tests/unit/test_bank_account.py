import pytest

from src.bank_account import BankAccount, InsufficientFundsException

pytestmark = pytest.mark.unit


class TestBankAccount:
    def test_should_raise_insufficient_funds_and_preserve_balance(self) -> None:
        # Arrange
        account = BankAccount(account_number="PL1000", initial_balance=500.0)

        # Act & Assert Exception
        with pytest.raises(InsufficientFundsException) as exc_info:
            account.withdraw(600.0)

        assert "insufficient funds" in str(exc_info.value).lower()

        # Critical Assert: State Invariance verification
        assert account.balance == 500.0, "Balance must remain unchanged after failed withdrawal"

    def test_should_prevent_negative_deposits(self) -> None:
        # Arrange
        account = BankAccount(account_number="PL1000", initial_balance=300.0)

        # Act & Assert
        with pytest.raises(ValueError, match="strictly positive"):
            account.deposit(-50.0)

        # Assert State Invariance
        assert account.balance == 300.0

    def test_should_transfer_funds_between_accounts_successfully(self) -> None:
        # Arrange
        source = BankAccount("PL1001", 1000.0)
        target = BankAccount("PL1002", 200.0)

        # Act
        source.transfer_to(target, 400.0)

        # Assert
        assert source.balance == 600.0
        assert target.balance == 600.0
