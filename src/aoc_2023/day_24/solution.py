"""
Advent of Code 2023
Day 24: Never Tell Me The Odds
"""

import re

import numpy as np

REGEX_PATTERN = re.compile(r"test area: (?P<min_area>\d+)\-(?P<max_area>\d+)")


class Stone:
    def __init__(self, position: tuple[int, int, int], velocity: tuple[int, int, int]):
        self.position = position
        self.velocity = velocity

    @property
    def px(self) -> int:
        return self.position[0]

    @property
    def py(self) -> int:
        return self.position[1]

    @property
    def pz(self) -> int:
        return self.position[2]

    @property
    def vx(self) -> int:
        return self.velocity[0]

    @property
    def vy(self) -> int:
        return self.velocity[1]

    @property
    def vz(self) -> int:
        return self.velocity[2]



def parse_input(puzzle_input: list[str]) -> tuple[int, int, list[Stone]]:
    match = re.match(REGEX_PATTERN, puzzle_input[0])
    assert match is not None
    min_bounds = int(match.group("min_area"))
    max_bounds = int(match.group("max_area"))

    stones: list[Stone] = []
    for line in puzzle_input[1:]:
        pos, vel = line.split(" @ ")
        px, py, pz = map(int, pos.split(", "))
        vx, vy, vz = map(int, vel.split(", "))
        stones.append(Stone((px, py, pz), (vx, vy, vz)))
    return min_bounds, max_bounds, stones


def solve_part_1(puzzle_input: list[str]) -> int:
    min_bounds, max_bounds, stones = parse_input(puzzle_input)

    num_intersections_in_test_area = 0
    for i, stone_1 in enumerate(stones):
        for stone_2 in stones[i + 1:]:

            m1, m2 = (stone_1.vy / stone_1.vx), (stone_2.vy / stone_2.vx)
            if m1 == m2:
                continue

            x = (stone_2.py - stone_1.py + m1 * stone_1.px - m2 * stone_2.px) / (m1 - m2)
            y = stone_1.py + m1 * (x - stone_1.px)

            t1 = (x - stone_1.px) / stone_1.vx
            t2 = (x - stone_2.px) / stone_2.vx

            if (t1 >= 0) and (t2 >= 0) and (min_bounds <= x <= max_bounds) and (min_bounds <= y <= max_bounds):
                num_intersections_in_test_area += 1

    return num_intersections_in_test_area


def solve_part_2(puzzle_input: list[str]):
    _, _, stones = parse_input(puzzle_input)

    # we only need 4 stones' positions/velocities to solve for 6 unknowns
    # since each pair of stones gives us 2 equations
    (s1, s2, s3, s4) = stones[:4]

    # README.md contains derivation of matrix A and vector b
    A = np.array([
        [s2.vy - s1.vy, -(s2.vx - s1.vx), 0, -(s2.py - s1.py), s2.px - s1.px, 0],
        [s2.vz - s1.vz, 0, -(s2.vx - s1.vx), -(s2.pz - s1.pz), 0, s2.px - s1.px],
        [s3.vy - s2.vy, -(s3.vx - s2.vx), 0, -(s3.py - s2.py), s3.px - s2.px, 0],
        [s3.vz - s2.vz, 0, -(s3.vx - s2.vx), -(s3.pz - s2.pz), 0, s3.px - s2.px],
        [s4.vy - s3.vy, -(s4.vx - s3.vx), 0, -(s4.py - s3.py), s4.px - s3.px, 0],
        [s4.vz - s3.vz, 0, -(s4.vx - s3.vx), -(s4.pz - s3.pz), 0, s4.px - s3.px],
    ])
    b = np.array([
        -s1.px * s1.vy + s2.px * s2.vy + s1.py * s1.vx - s2.py * s2.vx,
        -s1.px * s1.vz + s2.px * s2.vz + s1.pz * s1.vx - s2.pz * s2.vx,
        -s2.px * s2.vy + s3.px * s3.vy + s2.py * s2.vx - s3.py * s3.vx,
        -s2.px * s2.vz + s3.px * s3.vz + s2.pz * s2.vx - s3.pz * s3.vx,
        -s3.px * s3.vy + s4.px * s4.vy + s3.py * s3.vx - s4.py * s4.vx,
        -s3.px * s3.vz + s4.px * s4.vz + s3.pz * s3.vx - s4.pz * s4.vx,
    ])
    [x, y, z, _, _, _] = map(round, np.linalg.solve(A, b))

    return int(x + y + z)
