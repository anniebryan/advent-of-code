"""
Advent of Code 2022
Day 18: Boiling Boulders
"""

from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Generator


@dataclass(frozen=True)
class Cube:
    x: int
    y: int
    z: int

    def get_sides(self) -> set[tuple[str, int, int, int]]:
        x, y, z = self.x, self.y, self.z
        return {
            ("xy", x - 1, y - 1, z - 1),
            ("xz", x - 1, y - 1, z - 1),
            ("yz", x - 1, y - 1, z - 1),
            ("xy", x - 1, y - 1, z),
            ("xz", x - 1, y, z - 1),
            ("yz", x, y - 1, z - 1),
        }

    def neighbors(self) -> Generator["Cube"]:
        x, y, z = self.x, self.y, self.z
        yield Cube(x + 1, y, z)
        yield Cube(x - 1, y, z)
        yield Cube(x, y + 1, z)
        yield Cube(x, y - 1, z)
        yield Cube(x, y, z + 1)
        yield Cube(x, y, z - 1)



def parse_input(puzzle_input: list[str]) -> list[Cube]:
    cubes = []
    for row in puzzle_input:
        x, y, z = row.split(",")
        cubes.append(Cube(int(x), int(y), int(z)))
    return cubes


def _get_all_sides(cubes: list[Cube]) -> dict[tuple[str, int, int, int], int]:
    all_sides: dict[tuple[str, int, int, int], int] = defaultdict(int)
    for cube in cubes:
        for side in cube.get_sides():
            all_sides[side] += 1
    return all_sides


def _unique_sides(cubes: list[Cube]) -> list[tuple[str, int, int, int]]:
    all_sides = _get_all_sides(cubes)
    return [s for s in all_sides if all_sides[s] == 1]


def _unreachable_air_space(cubes: list[Cube]) -> list[Cube]:
    # maps (x, y, z) -> True if reachable, else False
    air_space: dict[Cube, bool] = {}

    xs = list(map(lambda cube: cube.x, cubes))
    ys = list(map(lambda cube: cube.y, cubes))
    zs = list(map(lambda cube: cube.z, cubes))
    for x in range(min(xs) - 1, max(xs) + 1):
        for y in range(min(ys) - 1, max(ys) + 1):
            for z in range(min(zs) - 1, max(zs) + 1):
                if Cube(x, y, z) not in cubes:
                    air_space[Cube(x, y, z)] = False

    # run BFS
    queue = deque()
    seen = set()
    start = Cube(min(xs) - 1, min(ys) - 1, min(zs) - 1)
    queue.append(start)
    seen.add(start)
    while queue:
        cube = queue.popleft()
        air_space[cube] = True
        for neighbor in cube.neighbors():
            if neighbor in air_space and neighbor not in seen:
                queue.append(neighbor)
                seen.add(neighbor)

    return [cube for cube in air_space if not air_space[cube]]


def solve_part_1(puzzle_input: list[str]) -> int:
    cubes = parse_input(puzzle_input)
    return len(_unique_sides(cubes))


def solve_part_2(puzzle_input: list[str]) -> int:
    cubes = parse_input(puzzle_input)
    internal = set().union(side for cube in _unreachable_air_space(cubes) for side in cube.get_sides())
    return len([side for side in _unique_sides(cubes) if side not in internal])
