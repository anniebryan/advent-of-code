"""Defines a class for storing and navigating two-dimensional grids."""


import heapq
from typing import Iterable


class Grid:
    """Represents a 2-D grid indexed by row and column."""

    def __init__(self, exclude_vals: set[str] = {"#"}):
        self.values = {}
        self.min_i = None
        self.max_i = None
        self.min_j = None
        self.max_j = None
        self.width = 0
        self.height = 0
        self.exclude_vals = exclude_vals

    @classmethod
    def from_puzzle_input(cls, puzzle_input: list[str], exclude_vals: set[str] = {"#"}) -> "Grid":
        """Creates a grid from rows of puzzle input."""
        g = Grid(exclude_vals)
        for i, row in enumerate(puzzle_input):
            for j, val in enumerate(row):
                g.set(i, j, val)
        return g

    def repeat(self, n_i: int, n_j: int) -> "Grid":
        """Returns a grid tiled ``n_i`` times vertically and ``n_j`` times horizontally."""
        g = Grid()
        for i in range(self.height * n_i):
            for j in range(self.width * n_j):
                g.set(i, j, self.at(i % self.height, j % self.width))
        return g

    def at(self, i: int, j: int, default_value: int | str | None = None) -> int | str:
        """Returns the value at the given row and column."""
        val = self.values.get((i, j), default_value)
        if val is None:
            raise KeyError
        return val

    def values_at_row(self, row: int) -> dict[tuple[int, int], str]:
        """Returns the coordinates and values of cells in the given row."""
        return {(i, j): val for (i, j), val in self.values.items() if i == row}

    def values_at_column(self, column: int) -> dict[tuple[int, int], str]:
        """Returns the coordinates and values of cells in the given column."""
        return {(i, j): val for (i, j), val in self.values.items() if j == column}

    def in_bounds(self, i: int, j: int) -> bool:
        """Returns whether the grid contains a cell at the given coordinates."""
        return (i, j) in self.values

    def __iter__(self):
        """Iterates over grid coordinates in sorted order."""
        for i, j in sorted(self.values.keys()):
            yield (i, j)

    def __repr__(self, default_value: str = ".", current_pos: tuple[int, int] | None = None) -> str:
        """Returns a row-by-row string representation of the grid."""
        if self.min_i is None or self.max_i is None or self.min_j is None or self.max_j is None:
            return ""
        output = []
        for i in range(self.min_i - 1, self.max_i + 2):
            s = []
            for j in range(self.min_j - 1, self.max_j + 2):
                val = str(self.values.get((i, j), default_value))
                if (i, j) == current_pos:
                    s.append(f"[{val}]")
                elif current_pos is None:
                    s.append(f"{val}")
                else:
                    s.append(f" {val} ")
            if current_pos is None:
                output.append("".join(s))
            else:
                output.append(" ".join(s).replace("  ", " "))
        return "\n".join(output)

    def set(self, i: int, j: int, val: int | str) -> None:
        """Sets a cell's value and updates the grid's dimensions."""
        self.values[(i, j)] = val
        self.max_i = i if self.max_i is None else max(self.max_i, i)
        self.min_i = i if self.min_i is None else min(self.min_i, i)
        self.max_j = j if self.max_j is None else max(self.max_j, j)
        self.min_j = j if self.min_j is None else min(self.min_j, j)
        self.height = self.max_i - self.min_i + 1
        self.width = self.max_j - self.min_j + 1

    def __eq__(self, other) -> bool:
        """Returns whether another grid has the same dimensions and cell values."""
        if not isinstance(other, Grid):
            return False
        return (self.width == other.width) and (self.height == other.height) and (self.values == other.values)

    def where(self, val: str) -> list[tuple[int, int]]:
        """Returns the coordinates of cells that contain the given value."""
        return [(i, j) for (i, j), v in self.values.items() if v == val]

    def neighbors(
        self,
        point: tuple[int, int],
        *,
        allow_wrap_around: bool = False,
        include_diagonals: bool = False,
    ) -> Iterable[tuple[int, int]]:
        """
        Returns the neighboring coordinates of a point.

        Args:
            point: The row and column whose neighbors are returned.
            allow_wrap_around: Whether neighbors wrap across the grid edges.
            include_diagonals: Whether diagonal cells are included.
        """
        (i, j) = point
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        if include_diagonals:
            directions += [(1, 1), (-1, 1), (-1, -1), (1, -1)]
        for di, dj in directions:
            (ni, nj) = (i + di, j + dj)

            if allow_wrap_around:
                (wrapped_ni, wrapped_nj) = (ni % self.height, nj % self.width)
                if self.in_bounds(wrapped_ni, wrapped_nj) and self.at(wrapped_ni, wrapped_nj) not in self.exclude_vals:
                    yield (ni, nj)

            else:
                if self.in_bounds(ni, nj) and self.at(ni, nj) not in self.exclude_vals:
                    yield (ni, nj)

    def dijkstra(
        self,
        start: tuple[int, int],
        *,
        max_path_length: int | None = None,
        allow_wrap_around: bool = False,
    ) -> dict[tuple[int, int], int]:
        """Returns shortest path lengths from ``start`` using unit-cost moves.

        Args:
            start: The coordinate where the search begins.
            max_path_length: The maximum distance included in the results.
            allow_wrap_around: Whether moves wrap across the grid edges.
        """
        q = [(0, start)]
        dists = {start: 0}
        visited = set()

        while q:
            dist_so_far, curr = heapq.heappop(q)
            if curr in visited:
                continue
            if max_path_length is not None and dist_so_far > max_path_length:
                continue

            visited.add(curr)
            dists[curr] = dist_so_far

            for n in self.neighbors(curr, allow_wrap_around=allow_wrap_around):
                heapq.heappush(q, (dist_so_far + 1, n))

        return dists
