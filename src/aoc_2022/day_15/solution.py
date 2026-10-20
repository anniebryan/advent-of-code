"""
Advent of Code 2022
Day 15: Beacon Exclusion Zone
"""

from collections import defaultdict

import regex as re

REGEX_PATTERN = re.compile(
    r"Sensor at x=(?P<sensor_x>-?\d+), y=(?P<sensor_y>-?\d+): "
    r"closest beacon is at x=(?P<beacon_x>-?\d+), y=(?P<beacon_y>-?\d+)"
)

def parse_input(puzzle_input: list[str]) -> tuple[int, int, set[tuple[int, int, int, int]], dict[int, set[int]]]:
    row = int(puzzle_input[0])
    max_to_search = int(puzzle_input[1])

    sensor_beacon_coordinates = set()
    beacons: dict[int, set[int]] = defaultdict(set)

    for line in puzzle_input[2:]:
        match = re.match(REGEX_PATTERN, line)
        assert match is not None
        sensor_x = int(match.group("sensor_x"))
        sensor_y = int(match.group("sensor_y"))
        beacon_x = int(match.group("beacon_x"))
        beacon_y = int(match.group("beacon_y"))

        sensor_beacon_coordinates.add((sensor_x, sensor_y, beacon_x, beacon_y))
        beacons[beacon_y].add(beacon_x)

    return row, max_to_search, sensor_beacon_coordinates, beacons


def _get_impossible_beacon_ranges(sensor_beacon_coordinates, verbose=False):
    # maps row -> list of tuples (a, b) where a beacon cannot exist in any of the points (a, row)...(b - 1, row)
    impossible_ranges = defaultdict(list)

    manhattan_distance = lambda x1, y1, x2, y2: abs(x1 - x2) + abs(y1 - y2)

    for i, (sensor_x, sensor_y, beacon_x, beacon_y) in enumerate(sensor_beacon_coordinates):
        if verbose:
            print(f"Row {i + 1}/{len(sensor_beacon_coordinates)}")

        d = manhattan_distance(sensor_x, sensor_y, beacon_x, beacon_y)
        for y in range(-d, d + 1):
            row = sensor_y + y
            max_x = d - abs(y)
            impossible_ranges[row].append((sensor_x - max_x, sensor_x + max_x + 1))

    return impossible_ranges


def _find_impossible_positions(impossible_ranges, beacons, row):
    impossible_positions = set()

    for a, b in impossible_ranges[row]:
        for i in range(a, b):
            if i not in beacons[row]:
                impossible_positions.add(i)

    return impossible_positions


def _find_remaining_sensor(sensor_beacon_coordinates, max_to_search):
    impossible_ranges = _get_impossible_beacon_ranges(sensor_beacon_coordinates)
    for i in range(max_to_search + 1):
        sorted_ranges = sorted(impossible_ranges[i], key=lambda r: r[0])
        max_found = sorted_ranges[0][1]
        for j in range(len(sorted_ranges) - 1):
            range_1 = sorted_ranges[j]
            range_2 = sorted_ranges[j + 1]
            if range_2[0] > max_found:
                return (range_1[1], i)
            max_found = max(max_found, range_2[1])
    raise ValueError("No remaining sensor found")


def solve_part_1(puzzle_input: list[str]):
    row, _, sensor_beacon_coordinates, beacons = parse_input(puzzle_input)
    row_to_impossible_ranges = _get_impossible_beacon_ranges(sensor_beacon_coordinates)
    return len(_find_impossible_positions(row_to_impossible_ranges, beacons, row))


def solve_part_2(puzzle_input: list[str]):
    _, max_to_search, sensor_beacon_coordinates, _ = parse_input(puzzle_input)
    x, y = _find_remaining_sensor(sensor_beacon_coordinates, max_to_search)
    return x * 4000000 + y
