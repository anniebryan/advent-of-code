"""
Advent of Code 2024
Day 14: Restroom Redoubt
"""

from collections import defaultdict
from dataclasses import dataclass
from math import prod

import regex as re

REGEX_PATTERN = re.compile(r"p=(?P<px>-?\d+),(?P<py>-?\d+) v=(?P<vx>-?\d+),(?P<vy>-?\d+)")


@dataclass(frozen=True)
class Robot:
    px: int
    py: int
    vx: int
    vy: int

    @classmethod
    def from_line(cls, line: str) -> "Robot":
        match = re.match(REGEX_PATTERN, line)
        assert match is not None
        px = int(match.group("px"))
        py = int(match.group("py"))
        vx = int(match.group("vx"))
        vy = int(match.group("vy"))
        return Robot(px, py, vx, vy)

    def timestamp(self, width: int, height: int) -> "Robot":
        new_x = (self.px + self.vx) % width
        new_y = (self.py + self.vy) % height
        return Robot(new_x, new_y, self.vx, self.vy)


def parse_input(puzzle_input: list[str]) -> tuple[set[Robot], int, int]:
    width = int(puzzle_input[0].removeprefix("width="))
    height = int(puzzle_input[1].removeprefix("height="))

    robots: set[Robot] = set()
    for line in puzzle_input[2:]:
        robots.add(Robot.from_line(line))

    return robots, width, height


def _timestamp(robots: set[Robot], width: int, height: int) -> set[Robot]:
    return {robot.timestamp(width, height) for robot in robots}


def _in_top_half(j: int, height: int) -> bool:
    return j < height // 2


def _in_left_half(i: int, width: int) -> bool:
    return i < width // 2


def _calc_safety_score(robots: set[Robot], width: int, height: int) -> int:
    quadrants: dict[int, int] = defaultdict(int)
    for robot in robots:
        if robot.py != height // 2 and robot.px != width // 2:
            q = 2 * int(_in_left_half(robot.px, width)) + int(_in_top_half(robot.py, height))
            quadrants[q] += 1
    return prod(quadrants.values())


def _overlap(robots: set[Robot]) -> bool:
    unique_pos = {(robot.px, robot.py) for robot in robots}
    return len(unique_pos) != len(robots)


def solve_part_1(puzzle_input: list[str]) -> int:
    robots, width, height = parse_input(puzzle_input)
    for _ in range(100):
        robots = _timestamp(robots, width, height)
    return _calc_safety_score(robots, width, height)


def solve_part_2(puzzle_input: list[str]) -> int:
    robots, width, height = parse_input(puzzle_input)
    i = 0
    while _overlap(robots):
        i += 1
        robots = _timestamp(robots, width, height)
    return i
