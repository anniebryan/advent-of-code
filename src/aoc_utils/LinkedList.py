"""Defines classes for representing a doubly linked list."""


from typing import Any


class Node:
    """Represents a node in a doubly linked list."""

    def __init__(self, val: Any):
        self.val = val
        self.next = None
        self.prev = None

    def __repr__(self) -> str:
        return str(self.val)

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

    def __repr__(self) -> str:
        if len(self.nodes) == 0:
            return "Empty LinkedList"
        if len(self.nodes) == 1:
            return f"LinkedList with a single element: {self.nodes}"
        return f"LinkedList with {len(self.nodes)} nodes: [" + " -> ".join(str(n) for n in self.nodes) + "]"

    def insert_node(self, val: Any, ix: int) -> None:
        if ix < 0:
            raise ValueError("Cannot call insert_node with ix < 0")
        if ix >= len(self.nodes):
            raise ValueError(f"Cannot insert a node into index {ix} since there are {len(self.nodes)} nodes")
        node_at_ix = self.nodes[ix]
        new_node = Node(val)
        new_node.next = node_at_ix.next
        node_at_ix.next = new_node
        new_node.prev = node_at_ix
        self.nodes = self.nodes[:ix + 1] + [new_node] + self.nodes[ix + 1:]

    def add_node(self, val: Any) -> None:
        """Adds a node with the given value to the end of the list."""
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
