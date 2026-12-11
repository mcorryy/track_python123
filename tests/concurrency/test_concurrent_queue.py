import threading
from concurrent.futures import ThreadPoolExecutor

import pytest

from src.concurrent_queue import ConcurrentQueue

pytestmark = pytest.mark.unit


def test_should_process_one_hundred_thousand_items_under_high_contention() -> None:
    total_items = 100_000
    num_producers = 8
    num_consumers = 8
    items_per_producer = total_items // num_producers

    queue: ConcurrentQueue[int] = ConcurrentQueue(capacity=500)
    consumed_items: set[int] = set()
    lock = threading.Lock()
    consumed_count = 0

    start_event = threading.Event()
    all_consumed = threading.Event()

    def consumer() -> None:
        nonlocal consumed_count
        start_event.wait()
        while not all_consumed.is_set():
            item = queue.get()
            if item is not None:
                with lock:
                    consumed_items.add(item)
                    consumed_count += 1
                    if consumed_count >= total_items:
                        all_consumed.set()

    def producer(producer_id: int) -> None:
        start_event.wait()
        start = producer_id * items_per_producer
        for i in range(items_per_producer):
            queue.put(start + i)

    with ThreadPoolExecutor(max_workers=num_producers + num_consumers) as executor:
        for _ in range(num_consumers):
            executor.submit(consumer)
        for p in range(num_producers):
            executor.submit(producer, p)

        # Release all threads simultaneously
        start_event.set()

        # Stop the queue BEFORE exiting ThreadPoolExecutor so blocked consumers wake up
        assert all_consumed.wait(timeout=10.0), "Timed out waiting for all items"
        queue.stop()

    assert consumed_count == total_items
    assert len(consumed_items) == total_items
