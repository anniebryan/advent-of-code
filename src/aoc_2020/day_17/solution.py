"""
Advent of Code 2020
Day 17: Conway Cubes
"""

from dataclasses import dataclass

NUM_CYCLES = 6


@dataclass(frozen=True)
class Cube:
    x: int
    y: int
    z: int
    w: int | None = None


def parse_input(puzzle_input: list[str], part_2: bool) -> set[Cube]:
    active = set()
    for i in range(len(puzzle_input)):
        row = puzzle_input[i]
        for j in range(len(row)):
            if row[j] == "#":
                if part_2:
                    active.add(Cube(i, j, 0, 0))
                else:
                    active.add(Cube(i, j, 0))
    return active


def _neighbors(cube: Cube, num_dim: int) -> set[Cube]:
    x, y, z, w = cube.x, cube.y, cube.z, cube.w
    ns = set()
    for i in {x - 1, x, x + 1}:
        for j in {y - 1, y, y + 1}:
            for k in {z - 1, z, z + 1}:
                if num_dim == 4:
                    assert w is not None
                    for l in {w - 1, w, w + 1}:  # noqa: E741
                        if x != i or y != j or z != k or w != l:
                            ns.add(Cube(i, j, k, l))
                else:
                    if x != i or y != j or z != k:
                        ns.add(Cube(i, j, k))
    return ns


def _add_cube(cube: Cube, active: set[Cube], num_dim: int) -> bool:
    if cube in active:
        return len(_neighbors(cube, num_dim) & active) in {2, 3}
    else:
        return len(_neighbors(cube, num_dim) & active) == 3


def _run_cycle(active: set[Cube], num_dim: int) -> set[Cube]:
    xs = [p.x for p in active]
    ys = [p.y for p in active]
    zs = [p.z for p in active]
    ws = [p.w for p in active]

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    min_z, max_z = min(zs), max(zs)

    if num_dim == 4:
        min_w, max_w = min(ws), max(ws)  # pyright: ignore[reportArgumentType]

    new_active: set[Cube] = set()
    for x in range(min_x - 1, max_x + 2):
        for y in range(min_y - 1, max_y + 2):
            for z in range(min_z - 1, max_z + 2):
                if num_dim == 3:
                    cube = Cube(x, y, z)
                    if _add_cube(cube, active, num_dim):
                        new_active.add(cube)
                else:
                    for w in range(min_w - 1, max_w + 2):
                        cube = Cube(x, y, z, w)
                        if _add_cube(cube, active, num_dim):
                            new_active.add(cube)
    return new_active


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    num_dim = 4 if part_2 else 3
    active = parse_input(puzzle_input, part_2)
    for _ in range(NUM_CYCLES):
        active = _run_cycle(active, num_dim)
    return len(active)


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
