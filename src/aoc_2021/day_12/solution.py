"""
Advent of Code 2021
Day 12: Passage Pathing
"""

from collections import defaultdict, deque
from typing import Generator


def parse_input(puzzle_input: list[str]) -> set[tuple[str, str]]:
    edges: set[tuple[str, str]] = set()
    for line in puzzle_input:
        x, y = line.split("-")
        edges.add((x.strip(), y.strip()))
    return edges


def _is_end(s: str) -> bool:
    return s == "end"


def _is_small(s: str) -> bool:
    return s.islower() and not _is_end(s)


def _get_neighbors(edges: set[tuple[str, str]]) -> dict[str, set[str]]:
    neighbors: dict[str, set[str]] = defaultdict(set)
    for edge in edges:
        x, y = edge
        if x != "start":
            neighbors[y].add(x)
        if y != "start":
            neighbors[x].add(y)
    return neighbors


def _cave_generator(neighbors: dict[str, set[str]], part_2: bool) -> Generator[list[str]]:
    queue: deque[tuple[list[str], str, set[str], str | None]] = deque()
    start_path = (["start"], "start", set(), None)
    queue.append(start_path)

    while queue:
        path, most_recent, small_caves_visited, small_cave_visited_twice = queue.popleft()

        for neighbor in neighbors[most_recent]:
            new_path = path + [neighbor]
            if _is_end(neighbor):
                yield new_path
            elif _is_small(neighbor):
                new_small_caves_visited = small_caves_visited.union({neighbor})
                if part_2:
                    if small_cave_visited_twice is None:
                        new_small_cave_visited_twice = neighbor if neighbor in small_caves_visited else None
                        queue.append((new_path, neighbor, new_small_caves_visited, new_small_cave_visited_twice))
                    elif neighbor != small_cave_visited_twice and neighbor not in small_caves_visited:
                        queue.append((new_path, neighbor, new_small_caves_visited, small_cave_visited_twice))
                elif neighbor not in small_caves_visited:
                    queue.append((new_path, neighbor, new_small_caves_visited, None))
            else:
                queue.append((new_path, neighbor, small_caves_visited, small_cave_visited_twice))


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    edges = parse_input(puzzle_input)
    neighbors = _get_neighbors(edges)
    return len(list(_cave_generator(neighbors, part_2)))


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
