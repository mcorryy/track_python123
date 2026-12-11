import pytest

from src.lru_cache import LruCache

pytestmark = pytest.mark.unit


@pytest.fixture
def cache() -> LruCache:
    # Provides a fresh capacity-3 cache for every test function
    return LruCache(capacity=3)


def test_should_evict_oldest_element_when_capacity_exceeded(cache: LruCache) -> None:
    cache.put("A", 1)
    cache.put("B", 2)
    cache.put("C", 3)

    cache.put("D", 4)

    assert cache.get("A") is None
    assert cache.get("B") == 2
    assert cache.get("C") == 3
    assert cache.get("D") == 4
    assert cache.size() == 3


def test_should_update_recency_on_get(cache: LruCache) -> None:
    small_cache = LruCache(capacity=2)
    small_cache.put("A", 10)
    small_cache.put("B", 20)

    assert small_cache.get("A") == 10
    small_cache.put("C", 30)

    assert small_cache.get("B") is None
    assert small_cache.get("A") == 10
    assert small_cache.get("C") == 30
