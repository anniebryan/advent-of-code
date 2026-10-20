"""
Advent of Code 2021
Day 3: Binary Diagnostic
"""

def _most_common(i: int, iterable: list[str]) -> str:
    return "1" if sum(int(n[i]) for n in iterable) >= len(list(iterable)) / 2 else "0"


def _least_common(i: int, iterable: list[str]) -> str:
    return "0" if sum(int(n[i]) for n in iterable) >= len(list(iterable)) / 2 else "1"


def _bin_to_dec(bin: str) -> int:
    return sum([2**i * int(bin[-i - 1]) for i in range(len(bin))])


def parse_input(puzzle_input: list[str]) -> list[str]:
    return [n.split("\n")[0] for n in puzzle_input]


def solve_part_1(puzzle_input: list[str]) -> int:
    report = parse_input(puzzle_input)
    gamma_rate = "".join([_most_common(i, report) for i in range(len(report[0]))])
    epsilon_rate = "".join([_least_common(i, report) for i in range(len(report[0]))])
    return _bin_to_dec(gamma_rate) * _bin_to_dec(epsilon_rate)


def solve_part_2(puzzle_input: list[str]) -> int:
    report = parse_input(puzzle_input)
    keep_most_common = report
    keep_least_common = report

    for i in range(len(report[0])):
        temp_most = list(filter(lambda n: n[i] == _most_common(i, keep_most_common), keep_most_common))
        if temp_most:
            keep_most_common = temp_most

        temp_least = list(filter(lambda n: n[i] == _least_common(i, keep_least_common), keep_least_common))
        if temp_least:
            keep_least_common = temp_least

    return _bin_to_dec(keep_most_common[0]) * _bin_to_dec(keep_least_common[0])
