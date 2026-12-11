from collections.abc import Generator

import pytest
from testcontainers.redis import RedisContainer

from src.redis_session_store import RedisSessionStore

pytestmark = pytest.mark.integration


@pytest.fixture(scope="module")
def redis_client() -> Generator[RedisSessionStore, None, None]:
    with RedisContainer("redis:7-alpine") as redis_container:
        host = redis_container.get_container_host_ip()
        port = int(redis_container.get_exposed_port(6379))
        store = RedisSessionStore(host, port)
        yield store


def test_should_store_and_retrieve_session_token(redis_client: RedisSessionStore) -> None:
    redis_client.set_session("session_123", "user_alice")

    session = redis_client.get_session("session_123")
    assert session == "user_alice"

    assert redis_client.get_session("session_nonexistent") is None


def test_should_delete_session(redis_client: RedisSessionStore) -> None:
    redis_client.set_session("temp_token", "user_bob")
    assert redis_client.get_session("temp_token") == "user_bob"

    redis_client.delete_session("temp_token")
    assert redis_client.get_session("temp_token") is None
