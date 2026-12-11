def naive_search(text: str, pattern: str) -> int:
    return text.find(pattern)


def kmp_search(text: str, pattern: str) -> int:
    if not pattern:
        return 0
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

    ti = 0
    pi = 0
    while ti < len(text):
        if pattern[pi] == text[ti]:
            ti += 1
            pi += 1
        if pi == len(pattern):
            return ti - pi
        elif ti < len(text) and pattern[pi] != text[ti]:
            if pi != 0:
                pi = lps[pi - 1]
            else:
                ti += 1
    return -1
