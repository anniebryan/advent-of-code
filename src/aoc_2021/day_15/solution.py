"""
Advent of Code 2021
Day 15: Chiton
"""

from aoc_utils import DirectedWeightedGraph


def parse_input(puzzle_input: list[str], part_2: bool) -> tuple[DirectedWeightedGraph, int, int]:
    num_cols, num_rows = len(puzzle_input[0]), len(puzzle_input)

    risk_levels = {}
    for i in range(num_rows):
        for j in range(num_cols):
            risk_level = int(puzzle_input[i][j])
            if part_2:
                for x in range(5):
                    for y in range(5):
                        risk_levels[i + num_cols * x, j + num_rows * y] = (risk_level + x + y - 1) % 9 + 1
            else:
                risk_levels[i, j] = risk_level

    graph = DirectedWeightedGraph()
    for (i, j) in risk_levels:
        for (n_i, n_j) in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
            if (n_i, n_j) in risk_levels:
                graph.insert_edge((i, j), (n_i, n_j), risk_levels[(n_i, n_j)])

    scale = 5 if part_2 else 1
    width, height = num_cols * scale, num_rows * scale

    return graph, width, height


def _get_min_risk(graph: DirectedWeightedGraph, width: int, height: int) -> int:
    start_node = (0, 0)
    end_node = (height - 1, width - 1)
    return graph.dijkstra(start_node)[end_node]


def solve_part_1(puzzle_input: list[str]):
    graph, width, height = parse_input(puzzle_input, False)
    return _get_min_risk(graph, width, height)


def solve_part_2(puzzle_input: list[str]):
    graph, width, height = parse_input(puzzle_input, True)
    return _get_min_risk(graph, width, height)
