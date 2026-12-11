from types import TracebackType


class ResourceHandle:
    """Represents an expensive managed resource (e.g., database connection, socket)."""

    def __init__(self, resource_id: int, pool: "ResourcePool") -> None:
        self.resource_id = resource_id
        self._pool = pool
        self.is_open = True

    def close(self) -> None:
        """Closes this handle permanently."""
        self.is_open = False

    def release(self) -> None:
        """Returns this handle to its parent pool for reuse."""
        self._pool.release(self)

    def __enter__(self) -> "ResourceHandle":
        if not self.is_open:
            raise RuntimeError("Cannot enter a closed handle")
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.release()


class ResourcePool:
    """Manages a bounded pool of reusable resources."""

    def __init__(self, max_capacity: int = 5) -> None:
        if max_capacity <= 0:
            raise ValueError("max_capacity must be positive")
        self.max_capacity = max_capacity
        self._available: list[ResourceHandle] = []
        self._created_count = 0
        self.is_closed = False

    def acquire(self) -> ResourceHandle:
        """Pulls a reusable handle from the pool, or allocates a new one if capacity permits."""
        if self.is_closed:
            raise RuntimeError("Cannot acquire from a closed pool")
        if self._available:
            return self._available.pop()
        if self._created_count < self.max_capacity:
            self._created_count += 1
            return ResourceHandle(self._created_count, self)
        raise RuntimeError("Pool exhausted: maximum capacity reached")

    def release(self, handle: ResourceHandle) -> None:
        """Returns an open handle to the pool. Closed handles are discarded."""
        if not handle.is_open:
            return
        if self.is_closed:
            handle.close()
            return
        self._available.append(handle)

    def close(self) -> None:
        """Closes the pool and invalidates all pooled resources."""
        self.is_closed = True
        while self._available:
            h = self._available.pop()
            h.close()

    @property
    def created_count(self) -> int:
        """Total number of physical handles instantiated."""
        return self._created_count

    @property
    def available_count(self) -> int:
        """Number of handles currently idle in the pool."""
        return len(self._available)

    def __enter__(self) -> "ResourcePool":
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.close()
