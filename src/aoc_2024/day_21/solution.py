"""
Advent of Code 2024
Day 21: Keypad Conundrum
"""

from collections import defaultdict

from aoc_utils import Grid

NUMERIC_KEYPAD = Grid.from_puzzle_input(["789", "456", "123", ".0A"])
DIRECTIONAL_KEYPAD = Grid.from_puzzle_input([".^A", "<v>"])


def parse_input(puzzle_input: list[str]) -> list[tuple[int, str]]:
    codes = []
    for code_str in puzzle_input:
        code_num = int("".join([ch for ch in code_str if ch != "A"]))
        codes.append((code_num, code_str))
    return codes


def _shortest_path(start_key: str, dest_key: str, keypad: Grid) -> str:
    (start_i, start_j) = keypad.where(start_key)[0]
    (dest_i, dest_j) = keypad.where(dest_key)[0]

    vertical = "v" * (dest_i - start_i) if dest_i > start_i else "^" * (start_i - dest_i)
    horizontal = ">" * (dest_j - start_j) if dest_j > start_j else "<" * (start_j - dest_j)

    if dest_j > start_j and keypad.at(dest_i, start_j) != ".":
        return f"{vertical}{horizontal}A"

    if keypad.at(start_i, dest_j) != ".":
        return f"{horizontal}{vertical}A"

    return f"{vertical}{horizontal}A"


def _get_adj_pair_counts(code: str) -> dict[tuple[str, str], int]:
    pair_counts = defaultdict(int)
    for start_key, dest_key in zip("A" + code, code):
        pair_counts[(start_key, dest_key)] += 1
    return pair_counts


def _get_next_pairs(pairs: dict[tuple[str, str], int], keypad: Grid) -> dict[tuple[str, str], int]:
    next_pairs = defaultdict(int)
    for (start_key, dest_key), num in pairs.items():
        path = _shortest_path(start_key, dest_key, keypad)
        for k, v in _get_adj_pair_counts(path).items():
            next_pairs[k] += v * num
    return next_pairs


def _len_shortest_sequence(code: str, num_directional_keypads: int) -> int:
    initial_pairs = _get_adj_pair_counts(code)
    next_pairs = _get_next_pairs(initial_pairs, NUMERIC_KEYPAD)
    for _ in range(num_directional_keypads):
        next_pairs = _get_next_pairs(next_pairs, DIRECTIONAL_KEYPAD)
    return sum(next_pairs.values())


def _get_total_complexity(codes: list[tuple[int, str]], num_directional_keypads: int):
    res = 0
    for code_num, code_str in codes:
        res += code_num * _len_shortest_sequence(code_str, num_directional_keypads)
    return res


def solve_part_1(puzzle_input: list[str]):
    codes = parse_input(puzzle_input)
    return _get_total_complexity(codes, 2)


def solve_part_2(puzzle_input: list[str]):
    codes = parse_input(puzzle_input)
    return _get_total_complexity(codes, 25)
