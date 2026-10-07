"""
Advent of Code 2020
Day 24: Lobby Layout
"""

from collections import defaultdict


def parse_input(puzzle_input: list[str]) -> list[list[str]]:
    instructions = []
    for line in puzzle_input:
        instruction = []
        i = 0
        while i < len(line):
            if line[i] in {"n", "s"}:
                instruction.append(line[i : i + 2])
                i += 2
            else:
                instruction.append(line[i])
                i += 1
        instructions.append(instruction)
    return instructions


def _flip_tile(instruction):
    i, j = 0, 0
    for step in instruction:
        if step == "e":
            i += 1
        elif step == "w":
            i -= 1
        elif step in {"ne", "se"}:
            i += 0.5
        elif step in {"nw", "sw"}:
            i -= 0.5

        if step in {"nw", "ne"}:
            j += 1
        elif step in {"sw", "se"}:
            j -= 1
    return i, j


def _process_all_instructions(instructions):
    flipped_tiles = defaultdict(int)
    for instruction in instructions:
        i, j = _flip_tile(instruction)
        flipped_tiles[(i, j)] += 1
    return flipped_tiles


def _get_black_tiles(flipped_tiles):
    return {tile for tile in flipped_tiles if flipped_tiles[tile] % 2 == 1}


def _get_adjacent_tiles(tile):
    i, j = tile
    return {(i + 1, j), (i + 0.5, j + 1), (i + 0.5, j - 1), (i - 1, j), (i - 0.5, j + 1), (i - 0.5, j - 1)}


def _num_black_adjacent_tiles(tile, black_tiles):
    adjacent_tiles = _get_adjacent_tiles(tile)
    return len([t for t in adjacent_tiles if t in black_tiles])


def _get_white_tiles(black_tiles):
    all_adjacent = set()
    for black_tile in black_tiles:
        adjacent = _get_adjacent_tiles(black_tile)
        all_adjacent |= adjacent
    return all_adjacent.difference(black_tiles)


def _wait_day(black_tiles):
    tiles_to_flip = set()
    for black_tile in black_tiles:
        num = _num_black_adjacent_tiles(black_tile, black_tiles)
        if num == 0 or num > 2:
            tiles_to_flip.add(black_tile)
    for white_tile in _get_white_tiles(black_tiles):
        num = _num_black_adjacent_tiles(white_tile, black_tiles)
        if num == 2:
            tiles_to_flip.add(white_tile)
    return tiles_to_flip


def _wait_n_days(flipped_tiles, n):
    black_tiles = _get_black_tiles(flipped_tiles)
    for _ in range(n):
        tiles_to_flip = _wait_day(black_tiles)
        for tile in tiles_to_flip:
            flipped_tiles[tile] += 1
        black_tiles = _get_black_tiles(flipped_tiles)
    return len(black_tiles)


def solve_part_1(puzzle_input: list[str]):
    instructions = parse_input(puzzle_input)
    flipped_tiles = _process_all_instructions(instructions)
    return len(_get_black_tiles(flipped_tiles))


def solve_part_2(puzzle_input: list[str]):
    instructions = parse_input(puzzle_input)
    flipped_tiles = _process_all_instructions(instructions)
    return _wait_n_days(flipped_tiles, 100)
