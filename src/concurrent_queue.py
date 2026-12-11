import threading
from collections import deque
from typing import Generic, TypeVar

T = TypeVar("T")


class ConcurrentQueue(Generic[T]):
    def __init__(self, capacity: int = 500) -> None:
        self.capacity = capacity
        self.queue: deque[T] = deque()
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)
        self.stopped = False

    def put(self, item: T) -> None:
        with self.lock:
            while len(self.queue) >= self.capacity and not self.stopped:
                self.not_full.wait()
            if self.stopped:
                return
            self.queue.append(item)
            self.not_empty.notify()

    def get(self) -> T | None:
        with self.lock:
            while not self.queue and not self.stopped:
                self.not_empty.wait()
            if not self.queue and self.stopped:
                return None
            item = self.queue.popleft()
            self.not_full.notify()
            return item

    def stop(self) -> None:
        with self.lock:
            self.stopped = True
            self.not_full.notify_all()
            self.not_empty.notify_all()
