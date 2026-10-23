"""
Advent of Code 2017
Day 21: Fractal Art
"""

from functools import lru_cache


class PixelGrid:
    def __init__(self, rows: list[str]):
        self.rows = rows
        self.size = len(self.rows)

    def __post_init__(self):
        row_lengths = {len(row) for row in self.rows}
        if len(row_lengths) != 1:
            raise ValueError("All rows must have the same length")
        if list(row_lengths)[0] != self.size:
            raise ValueError("PixelGrids must be squares")
        for row in self.rows:
            for char in row:
                if char not in (".", "#"):
                    raise ValueError(f"Invalid character: {char}")

    def __repr__(self) -> str:
        return "\n".join(self.rows)
        # return "/".join(self.rows)

    def __eq__(self, other_grid: "PixelGrid") -> bool:
        if not isinstance(other_grid, PixelGrid):
            return False
        if len(self.rows) != len(other_grid.rows):
            return False
        for row, other_row in zip(self.rows, other_grid.rows, strict=True):
            if row != other_row:
                return False
        return True

    def __hash__(self) -> int:
        return hash("/".join(self.rows))

    @property
    def num_on(self) -> int:
        n = 0
        for char in "".join(self.rows):
            if char == "#":
                n += 1
        return n

    def rotate(self) -> "PixelGrid":
        new_rows = []
        for i in range(self.size):
            new_row = "".join(row[i] for row in self.rows[::-1])
            new_rows.append(new_row)
        return PixelGrid(new_rows)

    def flip(self) -> "PixelGrid":
        return PixelGrid(self.rows[::-1])

    def divisible_by_n(self, n: int) -> bool:
        return self.size % n == 0

    def break_into_nxn_squares(self, n: int) -> list["PixelGrid"]:
        if not self.divisible_by_n(n):
            raise ValueError(f"Cannot divide a PixelGrid of size {self.size}x{self.size} into {n}x{n} squares")
        new_size = self.size // n
        pixel_grids: list["PixelGrid"] = []
        for g in range(new_size ** 2):
            new_grid_rows = []
            for i in range(n):
                new_row = []
                for j in range(n):
                    new_row.append(self.rows[n * (g // new_size) + i][n * (g % new_size) + j])
                new_grid_rows.append("".join(new_row))
            pixel_grids.append(PixelGrid(new_grid_rows))
        return pixel_grids

    @classmethod
    def join_squares(cls, squares: list["PixelGrid"]) -> "PixelGrid":
        sqrt_num_squares = int(len(squares) ** 0.5)
        if len(squares) != (sqrt_num_squares ** 2):
            raise ValueError(f"Cannot join {len(squares)}, must be a square")

        square_sizes = {s.size for s in squares}
        if len(square_sizes) != 1:
            raise ValueError(f"Cannot join squares of unequal sizes: {squares}")
        square_size = list(square_sizes)[0]

        new_rows = []
        for i in range(sqrt_num_squares * square_size):
            new_row = []
            for j in range(sqrt_num_squares * square_size):
                square = squares[sqrt_num_squares * (i // square_size) + (j // square_size)]
                new_row.append(square.rows[i % square_size][j % square_size])
            new_rows.append("".join(new_row))

        return PixelGrid(new_rows)

    def matches(self, rule: "Rule") -> bool:
        rotated_grid = PixelGrid(self.rows[:])
        for _ in range(4):
            if rotated_grid == rule.start_grid:
                return True
            if rotated_grid.flip() == rule.start_grid:
                return True
            rotated_grid = rotated_grid.rotate()
        return False

    @lru_cache
    def apply_rules_helper(self, rules: tuple["Rule"]) -> "PixelGrid":
        for rule in rules:
            if self.matches(rule):
                return rule.end_grid
        raise ValueError(f"Could not match {self} to any rule")

    def apply_rules(self, rules: list["Rule"]) -> "PixelGrid":
        if self.divisible_by_n(2):
            grids = self.break_into_nxn_squares(2)
        elif self.divisible_by_n(3):
            grids = self.break_into_nxn_squares(3)
        else:
            raise ValueError(f"Unexpected to have a PixelGrid of size {self.size}x{self.size}")

        new_grids: list["PixelGrid"] = []
        for g in grids:
            new_grids.append(g.apply_rules_helper(tuple(rules)))
        return PixelGrid.join_squares(new_grids)


class Rule:
    def __init__(self, start_grid: PixelGrid, end_grid: PixelGrid):
        self.start_grid = start_grid
        self.end_grid = end_grid

    def __repr__(self) -> str:
        return f"{self.start_grid} => {self.end_grid}"


START_GRID = PixelGrid([".#.", "..#", "###"])
NUM_ITERATIONS = 5


def parse_input(puzzle_input: list[str]) -> list[Rule]:
    rules: list[Rule] = []
    for line in puzzle_input:
        start_str, end_str = line.split(" => ")
        start_grid = PixelGrid(start_str.split("/"))
        end_grid = PixelGrid(end_str.split("/"))
        rules.append(Rule(start_grid, end_grid))
    return rules


def _solve(puzzle_input: list[str], num_iterations: int) -> int:
    rules = parse_input(puzzle_input)
    grid = START_GRID
    for i in range(num_iterations):
        grid = grid.apply_rules(rules)
        print(f"After {i + 1} iterations, {grid.num_on=}")
    return grid.num_on


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, 5)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, 18)
