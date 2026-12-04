"""
Advent of Code 2026
Day 4: Perilous Pier
"""

from collections import defaultdict


def _can_print(sequence_length: int, char_to_indices: dict[str, set[int]]) -> bool:
    max_index = max(i for indices in char_to_indices.values() for i in indices)
    char_to_all_indices = defaultdict(set)
    for ch, indices in char_to_indices.items():
        if ch == "?":
            continue
        for i in indices:
            j = i
            while j <= max_index:
                char_to_all_indices[ch].add(j)
                j += sequence_length
        for i in char_to_all_indices[ch]:
            if i not in char_to_indices[ch] and i not in char_to_indices["?"]:
                return False
    return True


def _min_instructions_required(barcode: str) -> int:
    unique_chars = set(barcode) - {"?"}
    if (sequence_length := len(unique_chars)) == 0:
        return 1

    char_to_indices = defaultdict(set)
    for i, ch in enumerate(barcode):
        char_to_indices[ch].add(i)

    while not _can_print(sequence_length, char_to_indices):
        sequence_length += 1
    return sequence_length


def solve_part_1(puzzle_input: list[str]) -> int:
    total = 0
    for barcode in puzzle_input:
        total += _min_instructions_required(barcode)
    return total


def solve_part_2(puzzle_input: list[str]) -> int:
    barcode = "".join(puzzle_input)
    return _min_instructions_required(barcode)
