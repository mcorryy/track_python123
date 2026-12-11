class QualityService:
    def __init__(self, service_id: str) -> None:
        if not service_id:
            raise ValueError("service_id must not be empty")
        self._service_id = service_id

    @property
    def service_id(self) -> str:
        return self._service_id

    def sanitize_token(self, raw_token: str | None) -> str | None:
        if not raw_token or not raw_token.strip():
            return None
        return raw_token.strip().lower()
