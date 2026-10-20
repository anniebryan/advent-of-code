"""
Advent of Code 2024
Day 18: RAM Run
"""

from aoc_utils import Grid


def parse_input(puzzle_input: list[str]) -> tuple[set[tuple[int, int]], list[tuple[int, int]]]:
    n_bytes = int(puzzle_input[0])
    coords = set()
    for line in puzzle_input[1 : n_bytes + 1]:
        a, b = line.split(",")
        coords.add((int(a), int(b)))
    remaining = []
    for line in puzzle_input[n_bytes + 1 :]:
        a, b = line.split(",")
        remaining.append((int(a), int(b)))
    return coords, remaining


def _coords_to_grid(coords: set[tuple[int, int]]) -> Grid:
    width = max(c[0] for c in coords)
    height = max(c[1] for c in coords)
    grid_input = []
    for y in range(height + 1):
        row = []
        for x in range(width + 1):
            if (x, y) in coords:
                row.append("#")
            else:
                row.append(".")
        grid_input.append("".join(row))
    return Grid.from_puzzle_input(grid_input)


def _path_exists(grid: Grid, start: tuple[int, int], end: tuple[int, int]) -> bool:
    dists = grid.dijkstra(start)
    return end in dists


def solve_part_1(puzzle_input: list[str]) -> int:
    coords, _ = parse_input(puzzle_input)
    grid = _coords_to_grid(coords)
    start = (0, 0)
    end = (grid.width - 1, grid.height - 1)
    dists = grid.dijkstra(start)
    return dists[end]


def solve_part_2(puzzle_input: list[str]) -> str:
    coords, remaining = parse_input(puzzle_input)
    grid = _coords_to_grid(coords)
    start = (0, 0)
    end = (grid.width - 1, grid.height - 1)
    for ri, rj in remaining:
        grid.set(rj, ri, "#")
        if not _path_exists(grid, start, end):
            return f"{ri},{rj}"
