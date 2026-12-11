def encode(text: str) -> str:
    if not text:
        return ""
    parts: list[str] = []
    current = text[0]
    count = 1
    for char in text[1:]:
        if char == current:
            count += 1
        else:
            parts.append(f"{count}:{current}")
            current = char
            count = 1
    parts.append(f"{count}:{current}")
    return "".join(parts)


def decode(encoded: str) -> str:
    result: list[str] = []
    index = 0
    while index < len(encoded):
        separator = encoded.index(":", index)
        count = int(encoded[index:separator])
        character = encoded[separator + 1]
        result.append(character * count)
        index = separator + 2
    return "".join(result)
