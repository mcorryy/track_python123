from datetime import datetime, timedelta


class AuthTokenManager:
    def __init__(self) -> None:
        self._token: str | None = None
        self._expiration: datetime | None = None

    def issue_token(self, token: str, ttl_minutes: int = 15) -> None:
        if not token:
            raise ValueError("Token cannot be empty")
        self._token = token
        self._expiration = datetime.now() + timedelta(minutes=ttl_minutes)

    def is_token_valid(self, token: str) -> bool:
        if not self._token or self._token != token:
            return False
        if not self._expiration:
            return False
        return datetime.now() < self._expiration

    def refresh_token(self, extension_minutes: int = 15) -> None:
        if not self._token:
            raise ValueError("No active token to refresh")
        self._expiration = datetime.now() + timedelta(minutes=extension_minutes)

    @property
    def remaining_seconds(self) -> int:
        if not self._expiration:
            return 0
        diff = (self._expiration - datetime.now()).total_seconds()
        return max(0, int(diff))
