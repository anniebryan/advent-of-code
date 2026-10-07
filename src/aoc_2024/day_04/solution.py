"""
Advent of Code 2024
Day 4
"""

def parse_input(puzzle_input: list[str]) -> tuple[dict[tuple[int, int], str], int, int]:
    graph = {}
    for i, row in enumerate(puzzle_input):
        for j, ch in enumerate(row):
            graph[(i, j)] = ch
    width = len(puzzle_input[0])
    height = len(puzzle_input)
    return graph, width, height


def solve_part_1(puzzle_input: list[str]):
    graph, width, height = parse_input(puzzle_input)
    valid_words = {"XMAS", "SAMX"}
    num_xmas = 0
    for i in range(height):
        for j in range(width - 3):
            word = "".join([graph[(i, j + x)] for x in range(4)])
            num_xmas += (word in valid_words)
    for i in range(height - 3):
        for j in range(width):
            word = "".join([graph[(i + x, j)] for x in range(4)])
            num_xmas += (word in valid_words)
    for i in range(height - 3):
        for j in range(width - 3):
            word = "".join([graph[(i + x, j + x)] for x in range(4)])
            num_xmas += (word in valid_words)
    for i in range(3, height):
        for j in range(width - 3):
            word = "".join([graph[(i - x, j + x)] for x in range(4)])
            num_xmas += (word in valid_words)
    return num_xmas


def solve_part_2(puzzle_input: list[str]):
    graph, width, height = parse_input(puzzle_input)
    valid_words = {"MAS", "SAM"}
    num_xmas = 0
    for i in range(height - 2):
        for j in range(width - 2):
            word_1 = "".join([graph[(i + x, j + x)] for x in range(3)])
            word_2 = "".join([graph[(i + 2 - x, j + x)] for x in range(3)])
            num_xmas += (word_1 in valid_words and word_2 in valid_words)
    return num_xmas
