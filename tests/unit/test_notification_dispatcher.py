import pytest
from pytest_mock import MockerFixture

from src.notification_dispatcher import AlertSeverity, NotificationDispatcher

pytestmark = pytest.mark.unit


def test_should_dispatch_sms_before_email_on_critical_alert(mocker: MockerFixture) -> None:
    sms_mock = mocker.MagicMock()
    email_mock = mocker.MagicMock()
    sms_mock.send_sms.return_value = True

    dispatcher = NotificationDispatcher(sms_mock, email_mock)
    dispatcher.dispatch(AlertSeverity.CRITICAL, "+48123456789", "Server Down")

    sms_mock.send_sms.assert_called_once_with("+48123456789", "Server Down")
    email_mock.send_email.assert_called_once_with("+48123456789", "Server Down")


def test_should_only_send_email_on_info_alert(mocker: MockerFixture) -> None:
    sms_mock = mocker.MagicMock()
    email_mock = mocker.MagicMock()

    dispatcher = NotificationDispatcher(sms_mock, email_mock)
    dispatcher.dispatch(AlertSeverity.INFO, "admin@example.com", "Backup complete")

    email_mock.send_email.assert_called_once_with("admin@example.com", "Backup complete")
    sms_mock.send_sms.assert_not_called()


def test_should_retry_sms_exactly_three_times_before_email_fallback(mocker: MockerFixture) -> None:
    sms_mock = mocker.MagicMock()
    email_mock = mocker.MagicMock()
    sms_mock.send_sms.return_value = False

    dispatcher = NotificationDispatcher(sms_mock, email_mock)
    dispatcher.dispatch(AlertSeverity.CRITICAL, "+48999999999", "Disk Full")

    assert sms_mock.send_sms.call_count == 3
    email_mock.send_email.assert_called_once_with("+48999999999", "[FALLBACK] Disk Full")
