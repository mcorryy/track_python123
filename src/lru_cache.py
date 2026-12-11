from collections import OrderedDict
from typing import Any


class LruCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be strictly positive")
        self._capacity: int = capacity
        self._cache: OrderedDict[str, Any] = OrderedDict()

    def put(self, key: str, value: Any) -> None:
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = value
        if len(self._cache) > self._capacity:
            self._cache.popitem(last=False)

    def get(self, key: str) -> Any | None:
        if key not in self._cache:
            return None
        self._cache.move_to_end(key)
        return self._cache[key]

    def size(self) -> int:
        return len(self._cache)

    def clear(self) -> None:
        self._cache.clear()
