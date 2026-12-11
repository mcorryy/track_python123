import gc
import tracemalloc

import pytest

from src.resource_pool import ResourcePool

pytestmark = pytest.mark.unit


class TestResourcePoolMemory:
    def test_should_reuse_instances_without_accumulating_allocations(self) -> None:
        """Verify that repeated acquire and release operations reuse the same handle."""
        pool = ResourcePool(max_capacity=5)

        # 10,000 acquire/release cycles
        for _ in range(10_000):
            handle = pool.acquire()
            assert handle.is_open is True
            pool.release(handle)

        # Invariant: exactly 1 handle was created because it was returned and reused every time!
        assert pool.created_count == 1
        assert pool.available_count == 1
        pool.close()

    def test_should_support_context_manager_syntax(self) -> None:
        """Verify automatic return to pool via with-statement."""
        with ResourcePool(max_capacity=3) as pool:
            with pool.acquire() as handle:
                assert handle.resource_id == 1
                assert handle.is_open is True
            # Released upon exiting with-block
            assert pool.available_count == 1

    def test_should_close_all_resources_when_pool_is_closed(self) -> None:
        """Verify that closing the pool destroys and closes all pooled handles."""
        pool = ResourcePool(max_capacity=3)
        h1 = pool.acquire()
        h2 = pool.acquire()
        pool.release(h1)
        pool.release(h2)

        pool.close()
        assert pool.is_closed is True
        assert pool.available_count == 0
        assert h1.is_open is False
        assert h2.is_open is False

        with pytest.raises(RuntimeError, match="closed pool"):
            pool.acquire()

    def test_should_not_leak_memory_under_heavy_cycling(self) -> None:
        """Verify bounded memory growth across 10,000 operations using tracemalloc."""
        pool = ResourcePool(max_capacity=5)

        # Warm-up run to allow Python internal bytecode/frame caching
        for _ in range(100):
            h = pool.acquire()
            pool.release(h)
        gc.collect()

        # Start tracking memory allocations
        tracemalloc.start()
        snapshot_before = tracemalloc.take_snapshot()

        # Execute 10,000 cycles
        for _ in range(10_000):
            handle = pool.acquire()
            pool.release(handle)

        # Run GC to clean up any transient cyclic frames
        gc.collect()
        snapshot_after = tracemalloc.take_snapshot()
        tracemalloc.stop()

        # Compute difference in allocated memory
        top_diffs = snapshot_after.compare_to(snapshot_before, "lineno")
        total_growth_bytes = sum(stat.size_diff for stat in top_diffs if stat.size_diff > 0)

        # Print top allocation sources for diagnostic visibility
        print(f"\nTotal net memory growth: {total_growth_bytes} bytes")
        for stat in top_diffs[:3]:
            print(f"  {stat}")

        # Assert no unbounded accumulation (threshold: < 20 KB for interpreter runtime overhead)
        assert total_growth_bytes < 20_000, (
            f"Memory leak detected: {total_growth_bytes} bytes accumulated"
        )
    def test_should_handle_capacity_limits_and_closed_states(self) -> None:
        """Cover validation, exhaustion, and closed-handle edge cases."""
        with pytest.raises(ValueError, match="positive"):
            ResourcePool(max_capacity=0)

        pool = ResourcePool(max_capacity=1)
        h1 = pool.acquire()

        with pytest.raises(RuntimeError, match="exhausted"):
            pool.acquire()

        h1.close()
        pool.release(h1)
        assert pool.available_count == 0

        with pytest.raises(RuntimeError, match="closed handle"), h1:
            pass

        pool2 = ResourcePool(max_capacity=1)
        h2 = pool2.acquire()
        pool2.close()
        pool2.release(h2)
        assert h2.is_open is False
