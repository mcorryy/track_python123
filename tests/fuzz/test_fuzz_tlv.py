import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from src.tlv_parser import TlvRecord, encode_tlv, parse_tlv

pytestmark = pytest.mark.unit


@settings(max_examples=10000, deadline=None)
@given(st.binary(min_size=0, max_size=512))
def test_fuzz_tlv_parser(data: bytes) -> None:
    try:
        records = parse_tlv(data)
        # Verify invariants on returned records
        for r in records:
            assert isinstance(r.tag, int)
            assert 0 <= r.tag <= 255
            assert isinstance(r.value, bytes)
    except (IndexError, MemoryError) as e:
        pytest.fail(f"Unhandled critical crash during parsing: {type(e).__name__}: {e}")


@st.composite
def valid_tlv_records(draw):
    records = draw(
        st.lists(
            st.builds(
                TlvRecord,
                tag=st.integers(min_value=0, max_value=255),
                value=st.binary(min_size=0, max_size=100),
            ),
            min_size=0,
            max_size=20,
        )
    )
    return records


@settings(max_examples=1000, deadline=None)
@given(records=valid_tlv_records())
def test_tlv_round_trip(records: list[TlvRecord]) -> None:
    encoded = encode_tlv(records)
    decoded = parse_tlv(encoded)

    assert decoded == records

def test_encode_tlv_rejects_invalid_records() -> None:
    with pytest.raises(ValueError, match="Tag must be between 0 and 255"):
        encode_tlv([TlvRecord(tag=256, value=b"a")])

    with pytest.raises(TypeError, match="Value must be bytes"):
        encode_tlv([TlvRecord(tag=1, value="not-bytes")])  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="Value is too long"):
        encode_tlv([TlvRecord(tag=1, value=b"x" * 65536)])
