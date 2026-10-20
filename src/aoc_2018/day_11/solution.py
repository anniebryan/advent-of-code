"""
Advent of Code 2018
Day 11: Chronal Charge
"""

import numpy as np

GRID_SIZE = 300


def parse_input(puzzle_input: list[str]) -> int:
    return int(puzzle_input[0])


def _get_power_level(x: int, y: int, serial_number: int) -> int:
    rack_id = x + 10
    power_level = rack_id * y
    power_level += serial_number
    power_level *= rack_id
    hundreds_digit = (power_level // 100) % 10
    return hundreds_digit - 5


def _get_total_power(top_left_x: int, top_left_y: int, size: int, serial_number: int) -> int:
    total_power = 0
    for i in range(size):
        for j in range(size):
            x = top_left_x + i
            y = top_left_y + j
            total_power += _get_power_level(x, y, serial_number)
    return total_power


def _find_largest_total_power(size: int, serial_number: int) -> str:
    max_power = _get_total_power(0, 0, size, serial_number)
    best_i, best_j = 0, 0
    for i in range(GRID_SIZE - size):
        for j in range(GRID_SIZE - size):
            total_power = _get_total_power(i, j, size, serial_number)
            if total_power > max_power:
                max_power = total_power
                best_i, best_j = i, j
    return f"{best_i},{best_j}"


def _consider_all_sizes(serial_number: int) -> str:
    powers: np.ndarray = np.fromfunction(lambda i, j: _get_power_level(i, j, serial_number), (GRID_SIZE, GRID_SIZE))  # pyright: ignore[reportAssignmentType]

    max_power = None
    for size in range(1, GRID_SIZE):
        boxes: np.ndarray = sum(powers[x:x - size, y:y - size] for x in range(size) for y in range(size))  # pyright: ignore[reportAssignmentType]
        power = int(boxes.max())
        if max_power is None or power > max_power:
            max_power = power
            best_size = size
            x, y = np.where(boxes == max_power)
            best_x, best_y = int(x[0]), int(y[0])

    return f"{best_x},{best_y},{best_size}"


def solve_part_1(puzzle_input: list[str]) -> str:
    serial_number = parse_input(puzzle_input)
    return _find_largest_total_power(3, serial_number)


def solve_part_2(puzzle_input: list[str]) -> str:
    serial_number = parse_input(puzzle_input)
    return _consider_all_sizes(serial_number)
