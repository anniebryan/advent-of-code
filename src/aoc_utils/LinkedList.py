"""Defines classes for representing a doubly linked list."""


from typing import Any


class Node:
    """Represents a node in a doubly linked list."""

    def __init__(self, val: Any):
        self.val = val
        self.next = None
        self.prev = None

    def link(self, node: "Node") -> None:
        """Links this node to the given node as its successor."""
        self.next = node
        node.prev = self


class LinkedList:
    """Represents a circular doubly linked list of nodes."""

    def __init__(self):
        self.nodes = []
        self.length = 0
        self.first_node = None
        self.last_node = None

    def add_node(self, val: Any) -> None:
        """Adds a node with the given value to the list."""
        node = Node(val)

        if self.first_node is None:
            self.first_node = node
            self.last_node = node

        assert self.last_node is not None

        node.link(self.first_node)
        self.last_node.link(node)

        self.last_node = node
        self.nodes.append(node)
        self.length += 1

    def move_node(self, node: Node) -> None:
        """Moves a node forward by a number of positions derived from its value."""
        num_spaces = node.val % (self.length - 1)
        if num_spaces != 0:
            p = node
            for _ in range(num_spaces):
                p = p.next
                assert p is not None
            assert node.prev is not None
            node.prev.link(node.next)
            n = p.next
            p.link(node)
            assert n is not None
            node.link(n)
