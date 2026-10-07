"""
Advent of Code 2020
Day 5: Binary Boarding
"""


def parse_input(puzzle_input: list[str]) -> list[str]:
    return puzzle_input


def _binary_search(s, low_c, high_val):
    low, high = 0, high_val
    for c in s:
        mid = int((low + high) / 2)
        if c == low_c:  # lower half
            high = mid
        else:  # upper half
            low = mid + 1
    return low


def _get_seat_id(boarding_pass):
    row = _binary_search(boarding_pass[:7], "F", 127)
    col = _binary_search(boarding_pass[7:10], "L", 7)
    return 8 * row + col


def _highest_seat_id(boarding_passes):
    highest = 0
    for boarding_pass in boarding_passes:
        seat_id = _get_seat_id(boarding_pass)
        highest = max(highest, seat_id)
    return highest


def _all_seat_ids(boarding_passes):
    ids = set()
    for boarding_pass in boarding_passes:
        seat_id = _get_seat_id(boarding_pass)
        ids.add(seat_id)
    return sorted(list(ids))


def _find_missing_id(boarding_passes):
    ids = _all_seat_ids(boarding_passes)
    i, j = 0, len(ids) - 1
    while j > i + 1:
        mid = int((i + j) / 2)
        if ids[i] - i != ids[mid] - mid:
            j = mid
        else:
            i = mid
    return ids[j] - 1


def solve_part_1(puzzle_input: list[str]):
    boarding_passes = parse_input(puzzle_input)
    return _highest_seat_id(boarding_passes)


def solve_part_2(puzzle_input: list[str]):
    boarding_passes = parse_input(puzzle_input)
    return _find_missing_id(boarding_passes)
