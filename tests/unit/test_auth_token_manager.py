from datetime import timedelta

import freezegun
import pytest

from src.auth_token_manager import AuthTokenManager

pytestmark = pytest.mark.unit


def test_should_be_valid_before_ttl_and_expire_after_ttl() -> None:
    # Arrange: Freeze time at fixed epoch
    with freezegun.freeze_time("2026-10-01 12:00:00") as frozen_time:
        manager = AuthTokenManager()
        manager.issue_token("secret_token_123", ttl_minutes=15)

        # Act & Assert: Advance 14 minutes and 59 seconds (1 second before expiry)
        frozen_time.tick(delta=timedelta(minutes=14, seconds=59))
        assert manager.is_token_valid("secret_token_123") is True
        assert manager.remaining_seconds == 1

        # Advance by 2 seconds -> total 15 minutes and 1 second (expired)
        frozen_time.tick(delta=timedelta(seconds=2))
        assert manager.is_token_valid("secret_token_123") is False
        assert manager.remaining_seconds == 0


def test_should_extend_expiration_upon_refresh() -> None:
    with freezegun.freeze_time("2026-10-01 12:00:00") as frozen_time:
        manager = AuthTokenManager()
        manager.issue_token("session_token_abc", ttl_minutes=15)

        # Advance 10 minutes (5 minutes remaining)
        frozen_time.tick(delta=timedelta(minutes=10))
        assert manager.remaining_seconds == 300

        # Refresh token by another 15 minutes from now
        manager.refresh_token(extension_minutes=15)

        # Advance 14 minutes (total 24m elapsed) -> token still valid!
        frozen_time.tick(delta=timedelta(minutes=14))
        assert manager.is_token_valid("session_token_abc") is True

        # Advance 2 minutes (total 26m elapsed) -> token now expired
        frozen_time.tick(delta=timedelta(minutes=2))
        assert manager.is_token_valid("session_token_abc") is False


def test_should_reject_invalid_token_strings() -> None:
    with freezegun.freeze_time("2026-10-01 12:00:00"):
        manager = AuthTokenManager()
        manager.issue_token("correct_token", ttl_minutes=15)

        assert manager.is_token_valid("wrong_token") is False
        assert manager.is_token_valid("") is False
def test_should_handle_uninitialized_and_invalid_token_operations() -> None:
    manager = AuthTokenManager()

    assert manager.remaining_seconds == 0
    with pytest.raises(ValueError, match="No active token to refresh"):
        manager.refresh_token()

    with pytest.raises(ValueError, match="Token cannot be empty"):
        manager.issue_token("")

    manager.issue_token("valid_token")
    manager._expiration = None
    assert manager.is_token_valid("valid_token") is False
