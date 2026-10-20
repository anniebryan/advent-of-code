"""
Advent of Code 2018
Day 4: Repose Record
"""

from collections import defaultdict

import regex as re

REGEX_PATTERN = re.compile(r"\[(\d+)-(\d+)-(\d+) (\d+):(\d+)\] (.+)")


def parse_input(puzzle_input: list[str]) -> tuple[dict[int, int], dict[int, dict[int, int]]]:
    records = []
    for row in puzzle_input:
        match = re.match(REGEX_PATTERN, row)
        assert match is not None
        records.append(match.groups())

    # guard ID -> total minutes asleep
    total_minutes: dict[int, int] = defaultdict(int)

    # guard ID -> minute -> instances asleep
    ind_minutes: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))

    for line in sorted(records):
        if "Guard" in line[5]:
            guard_id = int(re.findall(r"\d+", line[5])[0])
        elif "asleep" in line[5]:
            min_0 = int(line[4])
        elif "wakes" in line[5]:
            min_1 = int(line[4])
            total_minutes[guard_id] += min_1 - min_0
            for m in range(min_0, min_1):
                ind_minutes[guard_id][m] += 1

    return total_minutes, ind_minutes


def solve_part_1(puzzle_input: list[str]) -> int:
    total_minutes, ind_minutes = parse_input(puzzle_input)
    max_guard, _ = max(total_minutes.items(), key=lambda t: t[1])
    max_minute, _ = max(ind_minutes[max_guard].items(), key=lambda t: t[1])
    return max_guard * max_minute


def solve_part_2(puzzle_input: list[str]) -> int:
    _, ind_minutes = parse_input(puzzle_input)
    common_minutes = {}
    for guard in ind_minutes:
        most_common_minute, time_at_minute = max(ind_minutes[guard].items(), key=lambda t: t[1])
        common_minutes[guard] = (most_common_minute, time_at_minute)
    final_guard = max(common_minutes, key=lambda x: common_minutes[x][1])
    final_minute = common_minutes[final_guard][0]
    return final_guard * final_minute
