"""
Advent of Code 2018
Day 13: Mine Cart Madness
"""

from aoc_utils import Grid


class Cart:
    def __init__(self, i: int, j: int, di: int, dj: int):
        self.i = i
        self.j = j
        self.di = di
        self.dj = dj
        self.num_intersections = 0

    def __repr__(self) -> str:
        return f"Cart({self.i}, {self.j}, {self.di}, {self.dj})"

    def __lt__(self, other):
        if not isinstance(other, Cart):
            return NotImplementedError
        if self.i == other.i:
            return self.j < other.j
        return self.i < other.i

    def turn_left(self) -> None:
        self.di, self.dj = -self.dj, self.di

    def turn_right(self) -> None:
        self.di, self.dj = self.dj, -self.di

    def handle_intersection(self) -> None:
        if self.num_intersections % 3 == 0:
            self.turn_left()
        elif self.num_intersections % 3 == 2:
            self.turn_right()
        self.num_intersections += 1

    def move(self, grid: Grid) -> None:
        self.i += self.di
        self.j += self.dj

        grid_val = grid.at(self.i, self.j)
        match grid_val:
            case "-":
                assert self.di == 0  # moving horizontally
                return
            case "|":
                assert self.dj == 0  # moving vertically
                return
            case "/":
                if self.di == 0:
                    return self.turn_left()
                elif self.dj == 0:
                    return self.turn_right()
            case "\\":
                if self.di == 0:
                    return self.turn_right()
                elif self.dj == 0:
                    return self.turn_left()
            case "+":
                return self.handle_intersection()

        raise NotImplementedError(f"{self.di=}, {self.dj=} {grid_val=}")


def parse_input(puzzle_input: list[str]) -> tuple[Grid, list[Cart]]:
    grid = Grid.from_puzzle_input(puzzle_input)
    carts: list[Cart] = []

    for (i, j) in grid.where("^"):
        carts.append(Cart(i, j, -1, 0))
        grid.set(i, j, "|")
    for (i, j) in grid.where("v"):
        carts.append(Cart(i, j, 1, 0))
        grid.set(i, j, "|")
    for (i, j) in grid.where(">"):
        carts.append(Cart(i, j, 0, 1))
        grid.set(i, j, "-")
    for (i, j) in grid.where("<"):
        carts.append(Cart(i, j, 0, -1))
        grid.set(i, j, "-")
            
    return grid, carts


def _tick(grid: Grid, carts: list[Cart], remove_carts: bool) -> tuple[list[Cart], tuple[int, int] | None]:
    new_carts: dict[tuple[int, int], Cart] = {(cart.i, cart.j): cart for cart in carts}
    for cart in sorted(carts):  # pyright: ignore[reportArgumentType]
        if remove_carts and (cart.i, cart.j) not in new_carts:
            continue
        del new_carts[(cart.i, cart.j)]
        cart.move(grid)
        cart_pos = (cart.i, cart.j)
        if cart_pos in new_carts:
            if remove_carts:
                del new_carts[cart_pos]
            else:
                return [], cart_pos
        else:
            new_carts[cart_pos] = cart
    return [cart for cart in new_carts.values()], None


def solve_part_1(puzzle_input: list[str]) -> str:
    grid, carts = parse_input(puzzle_input)
    collision = None
    while collision is None:
        carts, collision = _tick(grid, carts, remove_carts=False)
    return f"{collision[1]},{collision[0]}"


def solve_part_2(puzzle_input: list[str]) -> str:
    grid, carts = parse_input(puzzle_input)
    while len(carts) > 1:
        carts, _ = _tick(grid, carts, remove_carts=True)
    return "N/A" if len(carts) == 0 else f"{carts[0].j},{carts[0].i}"
