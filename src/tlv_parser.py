from dataclasses import dataclass


@dataclass
class TlvRecord:
    tag: int
    value: bytes


def parse_tlv(data: bytes) -> list[TlvRecord]:
    """Parse binary TLV data safely.

    Format per record:
    - 1 byte: Tag (0-255)
    - 2 bytes: Length (unsigned 16-bit integer, big-endian)
    - Length bytes: Value payload

    Defensively aborts if data is truncated or malformed.
    """
    if not data:
        return []

    records: list[TlvRecord] = []
    offset = 0

    while offset + 3 <= len(data):
        tag = data[offset]
        length = int.from_bytes(data[offset + 1 : offset + 3], byteorder="big")
        offset += 3

        if offset + length > len(data):
            # Truncated record -> defensive stop without throwing IndexError
            break

        value = data[offset : offset + length]
        records.append(TlvRecord(tag=tag, value=value))
        offset += length

    return records


def encode_tlv(records: list[TlvRecord]) -> bytes:
    """Encode TLV records into binary data."""
    result = bytearray()

    for record in records:
        if not 0 <= record.tag <= 255:
            raise ValueError("Tag must be between 0 and 255")

        if not isinstance(record.value, bytes):
            raise TypeError("Value must be bytes")

        if len(record.value) > 65535:
            raise ValueError("Value is too long")

        result.append(record.tag)
        result.extend(len(record.value).to_bytes(2, byteorder="big"))
        result.extend(record.value)

    return bytes(result)
