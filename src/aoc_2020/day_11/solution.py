"""
Advent of Code 2020
Day 11: Seating System
"""


def parse_input(puzzle_input: list[str]) -> list[str]:
    return puzzle_input


def _get_area_dimensions(grid):
    width = len(grid)
    height = len(grid[0])
    return width, height


def _get_seat_locations(grid):
    width, height = _get_area_dimensions(grid)
    seats = set()
    for i in range(width):
        for j in range(height):
            if grid[i][j] == "L":
                seats.add((i, j))
    return seats


def _get_visible_seats(grid, seats, i, j, adjacent):
    width, height = _get_area_dimensions(grid)
    visible_seats = set()
    for d_i in {-1, 0, 1}:
        for d_j in {-1, 0, 1}:
            if d_i != 0 or d_j != 0:
                x = i + d_i
                y = j + d_j
                if not adjacent:
                    while 0 <= x < width and 0 <= y < height and (x, y) not in seats:
                        x += d_i
                        y += d_j
                if (x, y) in seats:
                    visible_seats.add((x, y))
    return visible_seats


def _get_num_occupied(grid, seats, occupied, seat, adjacent):
    i, j = seat
    visible_seats = _get_visible_seats(grid, seats, i, j, adjacent)
    n = 0
    for a in visible_seats:
        if a in occupied:
            n += 1
    return n


def _timestep(grid, seats, occupied, adjacent, threshold):
    new_occupied = set()
    for seat in seats:
        if seat not in occupied:  # empty
            if _get_num_occupied(grid, seats, occupied, seat, adjacent) == 0:
                new_occupied.add(seat)
        else:  # occupied
            if _get_num_occupied(grid, seats, occupied, seat, adjacent) < threshold:
                new_occupied.add(seat)
    return new_occupied


def _run_until_steady_state(grid, adjacent, threshold):
    seats = _get_seat_locations(grid)
    occupied = set()
    new_occupied = _timestep(grid, seats, occupied, adjacent, threshold)
    while occupied != new_occupied:
        occupied = new_occupied
        new_occupied = _timestep(grid, seats, occupied, adjacent, threshold)
    return new_occupied


def solve_part_1(puzzle_input: list[str]):
    grid = parse_input(puzzle_input)
    return len(_run_until_steady_state(grid, True, 4))


def solve_part_2(puzzle_input: list[str]):
    grid = parse_input(puzzle_input)
    return len(_run_until_steady_state(grid, False, 5))
