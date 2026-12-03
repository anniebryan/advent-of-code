"""
Advent of Code 2016
Day 9: Explosives in Cyberspace
"""


def _decompressed_length(s: str, part_2: bool) -> int:
    length = 0
    while "(" in s:
        open_ix, close_ix = s.find("("), s.find(")")
        inner_substring = s[open_ix + 1 : close_ix]
        length += open_ix
        num_chars, num_repeats = [int(part) for part in inner_substring.split("x")]
        s = s[close_ix + 1:]
        if part_2:
            length += _decompressed_length(s[:num_chars], part_2) * num_repeats
        else:
            length += len(s[:num_chars]) * num_repeats
        s = s[num_chars:]
    length += len(s)
    return length


def solve_part_1(puzzle_input: list[str]) -> int:
    s = puzzle_input[0]
    return _decompressed_length(s, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    s = puzzle_input[0]
    return _decompressed_length(s, True)
