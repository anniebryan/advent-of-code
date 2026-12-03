"""
Advent of Code 2016
Day 3: Squares With Three Sides
"""


def parse_input(puzzle_input: list[str], part_2: bool) -> list[tuple[int, int, int]]:
    triangles = []
    for line in puzzle_input:
        triangles.append(tuple(int(x) for x in line.split()))
    if part_2:
        vertical_triangles = []
        for i in range(0, len(triangles), 3):
            for j in range(3):
                vertical_triangles.append(tuple(triangles[i + k][j] for k in range(3)))
        return vertical_triangles
    else:
        return triangles


def _num_possible(triangles: list[tuple[int, int, int]]) -> int:
    num_possible = 0
    for a, b, c in triangles:
        if a + b > c and a + c > b and b + c > a:
            num_possible += 1
    return num_possible


def solve_part_1(puzzle_input: list[str]) -> int:
    triangles = parse_input(puzzle_input, False)
    return _num_possible(triangles)


def solve_part_2(puzzle_input: list[str]) -> int:
    triangles = parse_input(puzzle_input, True)
    return _num_possible(triangles)
