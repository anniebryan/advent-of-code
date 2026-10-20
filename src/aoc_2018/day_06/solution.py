"""
Advent of Code 2018
Day 6: Chronal Coordinatesw
"""

from collections import defaultdict

from aoc_utils import Point

MAX_TOTAL_DISTANCE = 10_000


def parse_input(puzzle_input: list[str]) -> list[Point]:
    points: list[Point] = []
    for line in puzzle_input:
        x, y = line.split(", ")
        points.append(Point(int(x), int(y)))
    return points


def _get_min_max_bounds(points: list[Point]) -> tuple[int, int, int, int]:
    xs = [p.x for p in points]
    ys = [p.y for p in points]
    return min(xs), max(xs), min(ys), max(ys)


def _distances(p1: Point, points: list[Point]) -> dict[int, list[int]]:
    """
    Returns:
        A dict from `d` -> list of indices `i` such that `points[i]` is manhattan distance `d` away from `p1`
    """
    dists: dict[int, list[int]] = defaultdict(list)
    for i, p2 in enumerate(points):
        d = p1.manhattan_dist(p2)
        dists[d].append(i)
    return dists


def solve_part_1(puzzle_input: list[str]) -> int:
    points = parse_input(puzzle_input)
    x_min, x_max, y_min, y_max = _get_min_max_bounds(points)
    closest = defaultdict(int)

    # exclude perimeter points
    for x in range(x_min + 1 , x_max):
        for y in range(y_min + 1, y_max):
            dists = _distances(Point(x, y), points)
            _, indices = min(dists.items())
            if len(indices) == 1:
                ix = indices[0]
                closest[ix] += 1

    return max(closest.values())


def solve_part_2(puzzle_input: list[str]) -> int:
    points = parse_input(puzzle_input)
    x_min, x_max, y_min, y_max = _get_min_max_bounds(points)
    region = set()
    for x in range(x_min, x_max + 1):
        for y in range(y_min, y_max + 1):
            dists = _distances(Point(x, y), points)
            total_d = sum(d * len(indices) for d, indices in dists.items())
            if total_d < MAX_TOTAL_DISTANCE:
                region.add((x, y))
    return len(region)
