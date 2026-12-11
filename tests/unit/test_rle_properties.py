import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from src.rle_codec import decode, encode

pytestmark = pytest.mark.unit


def test_empty_string_round_trip() -> None:
    assert encode("") == ""
    assert decode("") == ""


def test_single_repeated_character() -> None:
    assert encode("aaaaa") == "5:a"


def test_text_with_digits_and_separator() -> None:
    text = "11::aa"
    assert decode(encode(text)) == text


@settings(max_examples=100)
@given(st.text())
def test_round_trip_for_generated_text(text: str) -> None:
    assert decode(encode(text)) == text
