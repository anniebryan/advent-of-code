"""
Advent of Code 2021
Day 8: Seven Segment Search
"""

from collections import defaultdict

TOP = "top"
TOP_LEFT = "top left"
TOP_RIGHT = "top right"
MIDDLE = "middle"
BOTTOM_LEFT = "bottom left"
BOTTOM_RIGHT = "bottom right"
BOTTOM = "bottom"

SEGMENTS = {TOP, TOP_LEFT, TOP_RIGHT, MIDDLE, BOTTOM_LEFT, BOTTOM_RIGHT, BOTTOM}

NUMS = {
    0: {TOP, TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT, BOTTOM},
    1: {TOP_RIGHT, BOTTOM_RIGHT},
    2: {TOP, TOP_RIGHT, MIDDLE, BOTTOM_LEFT, BOTTOM},
    3: {TOP, TOP_RIGHT, MIDDLE, BOTTOM_RIGHT, BOTTOM},
    4: {TOP_LEFT, TOP_RIGHT, MIDDLE, BOTTOM_RIGHT},
    5: {TOP, TOP_LEFT, MIDDLE, BOTTOM_RIGHT, BOTTOM},
    6: {TOP, TOP_LEFT, MIDDLE, BOTTOM_LEFT, BOTTOM_RIGHT, BOTTOM},
    7: {TOP, TOP_RIGHT, BOTTOM_RIGHT},
    8: {TOP, TOP_LEFT, TOP_RIGHT, MIDDLE, BOTTOM_LEFT, BOTTOM_RIGHT, BOTTOM},
    9: {TOP, TOP_LEFT, TOP_RIGHT, MIDDLE, BOTTOM_RIGHT, BOTTOM},
}


def parse_input(puzzle_input: list[str]) -> list[list[list[str]]]:
    return [[[val.strip() for val in x.split(" ")] for x in line.split(" | ")] for line in puzzle_input]


def _get_count(letter_counts: dict[str, int], loc: str) -> str:
    segment_counts = {segment: len(list(filter(lambda num: segment in NUMS[num], NUMS))) for segment in SEGMENTS}
    for letter, count in letter_counts.items():
        if count == segment_counts[loc]:
            return letter
    raise ValueError("Could not determine count")


def _get_signal(signals: list[str], length: int) -> str:
    for s in signals:
        if len(s) == length:
            return s
    raise ValueError(f"Could not find signal with {length=}")


def _get_loc(signal: str, exclude: set[str]) -> str:
    for letter in signal:
        if letter not in exclude:
            return letter
    raise ValueError("Could not determine loc")


def _get_output_number(line: list[list[str]]) -> int:
    signals, output = line
    letter_counts: dict[str, int] = defaultdict(int)
    for signal in signals:
        for letter in signal:
            letter_counts[letter] += 1

    top_left = _get_count(letter_counts, TOP_LEFT)
    bottom_left = _get_count(letter_counts, BOTTOM_LEFT)
    bottom_right = _get_count(letter_counts, BOTTOM_RIGHT)
    top_right = _get_loc(_get_signal(signals, len(NUMS[1])), {bottom_right})
    top = _get_loc(_get_signal(signals, len(NUMS[7])), {top_right, bottom_right})
    middle = _get_loc(_get_signal(signals, len(NUMS[4])), {top_left, top_right, bottom_right})
    bottom = _get_loc("".join(letter_counts.keys()), {top_left, bottom_left, bottom_right, top_right, top, middle})

    mapping = {
        top: TOP,
        top_left: TOP_LEFT,
        top_right: TOP_RIGHT,
        middle: MIDDLE,
        bottom_left: BOTTOM_LEFT,
        bottom_right: BOTTOM_RIGHT,
        bottom: BOTTOM,
    }

    digits = []
    for val in output:
        for num, locs in NUMS.items():
            if locs == {mapping[letter] for letter in val}:
                digits.append(num)
                break

    return int("".join(str(d) for d in digits))


def solve_part_1(puzzle_input: list[str]) -> int:
    lines = parse_input(puzzle_input)
    return sum([sum([1 * (len(item) in {2, 3, 4, 7}) for item in line[1]]) for line in lines])


def solve_part_2(puzzle_input: list[str]):
    lines = parse_input(puzzle_input)
    return sum(list(map(_get_output_number, lines)))
