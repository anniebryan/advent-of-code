"""Defines a class for representing two-dimensional points."""


class Point:
    """Represents a point with integer x and y coordinates."""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        """Returns the point's coordinates as a string."""
        return f"({self.x}, {self.y})"

    def __lt__(self, other: "Point") -> bool:
        """Returns whether this point sorts before another by x, then y."""
        if self.x == other.x:
            return self.y < other.y
        return self.x < other.x

    def manhattan_dist(self, other_point: "Point") -> int:
        """Returns the Manhattan distance to another point."""
        return abs(self.x - other_point.x) + abs(self.y - other_point.y)
