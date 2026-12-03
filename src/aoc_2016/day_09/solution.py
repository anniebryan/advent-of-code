"""
Advent of Code 2016
Day 9: Explosives in Cyberspace
"""

import re
from collections import deque


def _parse_parens(q: deque) -> tuple[int, int]:
    chars = []
    while (ch := q.popleft()) != ")":
        chars.append(ch)
    substring = "".join(chars)
    num_chars, num_repeats = substring.split("x")
    return int(num_chars), int(num_repeats)


def _decompress(s: str) -> str:
    if "(" not in s:
        return s
    open_paren_ix = s.index("(")
    close_paren_ix = s.index(")", open_paren_ix)
    match = re.match(r"(\d+)x(\d+)", s[open_paren_ix + 1 : close_paren_ix])
    if match is None:
        raise ValueError(f"String does not match expected pattern: {s}")
    num_chars = int(match.group(1))
    num_repeats = int(match.group(2))
    end_ix = close_paren_ix + num_chars
    return s[:open_paren_ix] + s[close_paren_ix + 1 : end_ix + 1] * num_repeats + _decompress(s[end_ix + 1:])


# TODO: speedup (currently 1.54e+03 seconds)
def _decompressed_length(s: str) -> int:
    if "(" not in s:
        return len(s)

    open_paren_ix = s.index("(")
    length = 0
    q = deque(s[open_paren_ix:])
    i = 0
    while q:
        if i % 100 == 0:
            print(f"{length=} {len(q)=}")
        i += 1
        ch = q.popleft()
        if ch == "(":
            num_chars, num_repeats = _parse_parens(q)
            chars_to_repeat = []
            for _ in range(num_chars):
                chars_to_repeat.append(q.popleft())
            q.extendleft(reversed(chars_to_repeat * num_repeats))
        else:
            length += 1
    return length


def solve_part_1(puzzle_input: list[str]):
    s = puzzle_input[0]
    return len(_decompress(s))


def solve_part_2(puzzle_input: list[str]):
    s = puzzle_input[0]
    return _decompressed_length(s)
