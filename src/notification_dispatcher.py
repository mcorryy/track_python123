from enum import Enum
from typing import Protocol


class AlertSeverity(Enum):
    INFO = "Info"
    WARNING = "Warning"
    CRITICAL = "Critical"


class ISmsSender(Protocol):
    def send_sms(self, recipient: str, message: str) -> bool: ...


class IEmailSender(Protocol):
    def send_email(self, recipient: str, message: str) -> None: ...


class NotificationDispatcher:
    def __init__(self, sms: ISmsSender, email: IEmailSender) -> None:
        self.sms = sms
        self.email = email

    def dispatch(self, severity: AlertSeverity, contact: str, text: str) -> None:
        if severity == AlertSeverity.INFO:
            self.email.send_email(contact, text)
            return

        if severity == AlertSeverity.CRITICAL:
            sent = False
            for _ in range(3):
                if self.sms.send_sms(contact, text):
                    sent = True
                    break
            self.email.send_email(contact, text if sent else f"[FALLBACK] {text}")
