"""
Advent of Code 2022
Day 20: Grove Positioning System
"""

from aoc_utils import LinkedList, Node


def parse_input(puzzle_input: list[str], part_2: bool) -> LinkedList:
    decryption_key = 811589153 if part_2 else 1
    ls = LinkedList()
    for row in puzzle_input:
        ls.add_node(int(row) * decryption_key)
    return ls


def _get_zero_node(ls: LinkedList) -> Node:
    for node in ls.nodes:
        if node.val == 0:
            return node
    raise ValueError


def _num_after_zero(ls: LinkedList, num: int) -> int:
    i = num % ls.length
    node = _get_zero_node(ls)
    for _ in range(i):
        node = node.next
        assert node is not None
    return node.val


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    ls = parse_input(puzzle_input, part_2)
    num_times = 10 if part_2 else 1

    nodes = ls.nodes
    for _ in range(num_times):
        for node in nodes:
            ls.move_node(node)
    return sum(_num_after_zero(ls, i) for i in [1000, 2000, 3000])


def solve_part_1(puzzle_input: list[str]):
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]):
    return _solve(puzzle_input, True)
