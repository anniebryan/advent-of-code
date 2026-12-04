"""
Advent of Code 2026
Day 3: Foggy Forest
"""

from collections import defaultdict

from aoc_utils import Grid


class Square:
    def __init__(self, vertices: list[tuple[int, int]]):
        self.vertices = sorted(vertices)
        if len(set(self.vertices)) != 4:
            raise ValueError("Number of unique vertices must be 4")

    def __eq__(self, other: "Square") -> bool:
        if not isinstance(other, Square):
            return False
        return self.vertices == other.vertices

    def __hash__(self) -> int:
        return hash(tuple(self.vertices))


def parse_input(puzzle_input: list[str]) -> list[tuple[int, int]]:
    return Grid.from_puzzle_input(puzzle_input).where("#")


def solve_part_1(puzzle_input: list[str]) -> int:
    points = parse_input(puzzle_input)
    xs = defaultdict(set)
    for x, y in points:
        xs[x].add(y)

    squares: set[Square] = set()

    for (x1, y1) in points:
        for (x2, y2) in points:
            if (x_diff := x2 - x1) <= 0:
                continue

            if y2 - y1 != x_diff:
                continue

            if y1 not in xs[x2]:
                continue

            if y2 not in xs[x1]:
                continue

            squares.add(Square([(x1, y1), (x1, y2), (x2, y1), (x2, y2)]))

    return len(squares)


def solve_part_2(puzzle_input: list[str]) -> int:
    points = parse_input(puzzle_input)
    xs = defaultdict(set)
    for x, y in points:
        xs[x].add(y)

    squares: set[Square] = set()

    for (x1, y1) in points:
        for (x2, y2) in points:
            if (x1, y1) == (x2, y2):
                continue

            if (x_diff := x2 - x1) < 0:
                continue

            if (y_diff := y2 - y1) < 0:
                continue

            x3, y3 = x1 - y_diff, y1 + x_diff
            if x3 not in xs or y3 not in xs[x3]:
                continue

            x4, y4 = x3 + x_diff, y3 + y_diff
            if x4 not in xs or y4 not in xs[x4]:
                continue

            squares.add(Square([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]))

    return len(squares)
