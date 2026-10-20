"""
Advent of Code 2022
Day 12: Hill Climbing Algorithm
"""

from aoc_utils import DirectedGraph, Grid


def parse_input(puzzle_input: list[str], part_2: bool) -> tuple[Grid, DirectedGraph, tuple[int, int], tuple[int, int]]:
    heights = Grid()
    start_loc = None
    end_loc = None

    for i, row in enumerate(puzzle_input):
        for j, value in enumerate(row):
            if value == "S":
                start_loc = (i, j)
                height = 1
            elif value == "E":
                end_loc = (i, j)
                height = 26
            else:
                height = ord(value) - ord("a") + 1
            heights.set(i, j, height)

    assert start_loc is not None
    assert end_loc is not None

    graph = DirectedGraph()

    for loc in heights:
        current_height = heights.at(*loc)
        assert isinstance(current_height, int)

        for neighbor in heights.neighbors(loc):
            neighbor_height = heights.at(*neighbor)
            assert isinstance(neighbor_height, int)
            if neighbor_height <= current_height + 1:
                source, target = (neighbor, loc) if part_2 else (loc, neighbor)
                graph.insert_edge(source, target)

    return heights, graph, start_loc, end_loc


def solve_part_1(puzzle_input: list[str]):
    _, graph, start_loc, end_loc = parse_input(puzzle_input, False)
    dists = graph.dijkstra(start_loc)
    return dists[end_loc]


def solve_part_2(puzzle_input: list[str]):
    heights, graph, _, end_loc = parse_input(puzzle_input, True)
    dists = graph.dijkstra(end_loc)
    return min(dists[loc] for loc in heights if heights.at(*loc) == 1 and loc in dists)
