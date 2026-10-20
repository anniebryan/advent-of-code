"""
Advent of Code 2025
Day 12: Christmas Tree Farm
"""

import re
from dataclasses import dataclass
from typing import Generator

import numpy as np

PRESENT_NUM_REGEX = re.compile(r"^(?P<num>\d+):$")
REGION_REGEX = re.compile(r"^(?P<width>\d+)x(?P<length>\d+): (?P<presents>.*)$")


@dataclass(frozen=True)
class Present:
    locs: set[tuple[int, int]]

    @property
    def height(self) -> int:
        if self.locs:
            return max(i for i, _ in self.locs) + 1
        return 0

    @property
    def width(self) -> int:
        if self.locs:
            return max(j for _, j in self.locs) + 1
        return 0

    @classmethod
    def from_puzzle_input(cls, puzzle_input: list[str]) -> "Present":
        locs = set()
        for i, line in enumerate(puzzle_input):
            for j, ch in enumerate(line):
                if ch == "#":
                    locs.add((i, j))
        return Present(locs)

    def __repr__(self) -> str:
        s = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                if (i, j) in self.locs:
                    row.append("#")
                else:
                    row.append(".")
            s.append("".join(row))
        return "\n".join(s)

    def get_rotated_variants(self, num_rotations: int = 1) -> Generator["Present"]:
        p = self
        for _ in range(num_rotations):
            p = Present({(j, p.height - i - 1) for (i, j) in p.locs})
            yield p

    def apply_offset(self, i_offset: int, j_offset: int) -> "Present":
        return Present({(i + i_offset, j + j_offset) for (i, j) in self.locs})

    def make_solid(self) -> "Present":
        return Present({(i, j) for i in range(self.height) for j in range(self.width)})


@dataclass(frozen=True)
class Region:
    width: int
    length: int
    shapes: list[int]


def parse_input(puzzle_input: list[str]) -> tuple[dict[int, Present], list[Region]]:
    presents: dict[int, Present] = {}

    while "" in puzzle_input:
        ix = puzzle_input.index("")
        match = re.match(PRESENT_NUM_REGEX, puzzle_input[0])
        assert match is not None
        present_num = int(puzzle_input[0].removesuffix(":"))
        presents[present_num] = Present.from_puzzle_input(puzzle_input[1:ix])
        puzzle_input = puzzle_input[ix + 1:]

    regions = []
    for line in puzzle_input:
        match = re.match(REGION_REGEX, line)
        assert match is not None
        width = int(match.group("width"))
        length = int(match.group("length"))
        shapes = [int(p) for p in match.group("presents").split()]
        regions.append(Region(width, length, shapes))

    return presents, regions


def _all_presents_can_fit(available_spaces: np.ndarray, shapes_to_fit: list[Present]) -> bool:
    if len(shapes_to_fit) == 0:
        return True

    if sum(len(shape.locs) for shape in shapes_to_fit) > len(available_spaces) * len(available_spaces[0]):
        return False

    shape = shapes_to_fit[0]  # consider first shape only
    for rotated_s in shape.get_rotated_variants(4):
        for i_offset in range(len(available_spaces) - rotated_s.height + 1):
            for j_offset in range(len(available_spaces[0]) - rotated_s.width + 1):
                offset_s = rotated_s.apply_offset(i_offset, j_offset)
                if all(available_spaces[i][j] == 1 for (i, j) in offset_s.locs):
                    new_available_spaces = available_spaces.copy()
                    for i, j in offset_s.locs:
                        new_available_spaces[i][j] = 0
                    if _all_presents_can_fit(new_available_spaces, shapes_to_fit[1:]):
                        return True
    return False


def solve_part_1(puzzle_input: list[str]) -> int:
    presents, regions = parse_input(puzzle_input)
    result = 0
    for region in regions:
        shapes_to_fit: list[Present] = []
        for i, num in enumerate(region.shapes):
            shapes_to_fit.extend([presents[i]] * num)
        available_spaces = np.array([[1] * region.width] * region.length, dtype=int)

        # first check if all shapes were solid (#) with no spaces, could they fit (faster)
        solid_shapes = [s.make_solid() for s in shapes_to_fit]
        if _all_presents_can_fit(available_spaces, solid_shapes):
            result += 1
        # then check shapes as-is (slower)
        elif _all_presents_can_fit(available_spaces, shapes_to_fit):
            result += 1
    return result


def solve_part_2(puzzle_input: list[str]) -> None:
    return
