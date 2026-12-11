import pytest

from src.string_search import kmp_search, naive_search

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("size", [1_024, 1_048_576], ids=["1-kb", "1-mb"])
def test_bench_naive_search(benchmark, size: int) -> None:
    text = "a" * size + "b"
    pattern = "aaaaab"
    result = benchmark(naive_search, text, pattern)
    assert result == size - 5


@pytest.mark.parametrize("size", [1_024, 1_048_576], ids=["1-kb", "1-mb"])
def test_bench_kmp_search(benchmark, size: int) -> None:
    text = "a" * size + "b"
    pattern = "aaaaab"
    result = benchmark(kmp_search, text, pattern)
    assert result == size - 5


def test_algorithms_return_same_result_on_repeated_pattern() -> None:
    text = "a" * 100_000 + "b"
    pattern = "aaaaab"
    assert naive_search(text, pattern) == kmp_search(text, pattern)
