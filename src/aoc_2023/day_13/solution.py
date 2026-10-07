"""
Advent of Code 2023
Day 13: Point of Incidence
"""

from collections import defaultdict
from typing import Iterable


def parse_input(puzzle_input: list[str]) -> tuple[list[dict], list[dict]]:
    i = 1
    all_rows, all_cols = [], []
    rows = {}
    cols = defaultdict(list)
    for row in puzzle_input:
        if row == "":
            cols = {i: "".join(col) for i, col in cols.items()}
            all_rows.append(rows)
            all_cols.append(cols)
            i = 1
            rows = {}
            cols = defaultdict(list)
            continue
        rows[i] = row
        for j, val in enumerate(row):
            cols[j + 1].append(val)
        i += 1
    cols = {i: "".join(col) for i, col in cols.items()}
    all_rows.append(rows)
    all_cols.append(cols)

    return all_rows, all_cols


def _lines_different(d: dict[int, str], indices_equal: dict[tuple[int, int], bool], mirror: int) -> set[tuple[int, int]]:
    lines = set()
    i = mirror
    j = mirror + 1
    while i >= 1 and j <= len(d):
        if not indices_equal[(i, j)]:
            lines.add((i, j))
        i -= 1
        j += 1
    return lines


def _num_chars_different(a: str, b: str) -> int:
    num = 0
    for sa, sb in zip(a, b):
        if sa != sb:
            num += 1
    return num


def _get_mirror(d: dict[int, str]) -> int:
    indices_equal = {(i, j): d[i] == d[j] for i in d for j in d}
    for mirror in range(1, len(d)):
        if len(_lines_different(d, indices_equal, mirror)) == 0:
            return mirror
    raise ValueError


def _get_new_mirror(d: dict[int, str]) -> int:
    indices_equal = {(i, j): d[i] == d[j] for i in d for j in d}
    for mirror in range(1, len(d)):
        l = _lines_different(d, indices_equal, mirror)
        if len(l) == 1:
            a, b = min(l)
            if _num_chars_different(d[a], d[b]) == 1:
                return mirror
    raise ValueError


def _calc_total(mirrors: Iterable) -> int:
    tot = 0
    for horiz_mirror, vert_mirror in mirrors:
        if horiz_mirror is not None:
            tot += horiz_mirror * 100
        if vert_mirror is not None:
            tot += vert_mirror
    return tot


def solve_part_1(puzzle_input: list[str]) -> int:
    mirrors = ((_get_mirror(rows), _get_mirror(cols)) for rows, cols in parse_input(puzzle_input))
    return _calc_total(mirrors)


def solve_part_2(puzzle_input: list[str]) -> int:
    mirrors = ((_get_new_mirror(rows), _get_new_mirror(cols)) for rows, cols in parse_input(puzzle_input))
    return _calc_total(mirrors)
