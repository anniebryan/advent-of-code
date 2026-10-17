"""Defines classes for representing variables and expressions."""


class Variable:
    """Represents a named variable with an optional integer value."""

    def __init__(self, name: str, value: int | None = None):
        self.name = name
        self.value = value


class Expression:
    """Represents a binary expression with left and right operands."""

    def __init__(
            self,
            left: "int | Variable | Expression",
            right: "int | Variable | Expression",
            operation: str,
    ):
        self.left = left
        self.right = right
        self.op_symbol = operation

    def __str__(self):
        """Returns the expression in parenthesized infix notation."""
        return f"({self.left} {self.op_symbol} {self.right})"
