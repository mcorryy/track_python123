import pytest

from src.quality_service import QualityService

pytestmark = pytest.mark.unit


def test_should_initialize_service_and_sanitize_tokens() -> None:
    with pytest.raises(ValueError, match="service_id must not be empty"):
        QualityService("")

    service = QualityService("auth-service")
    assert service.service_id == "auth-service"

    assert service.sanitize_token(None) is None
    assert service.sanitize_token("   ") is None
    assert service.sanitize_token("  AbC-123  ") == "abc-123"
