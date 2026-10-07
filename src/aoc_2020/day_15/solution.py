"""
Advent of Code 2020
Day 15: Rambunctious Recitation
"""


def parse_input(puzzle_input: list[str]) -> tuple[dict[int, int], int, int]:
    numbers = puzzle_input[0].split(",")
    history = {int(n): i + 1 for i, n in enumerate(numbers)}
    last_turn = int(numbers[-1])
    i = len(numbers) + 1
    return history, last_turn, i


def _take_turn(history, last_turn, i):
    """
    history: dictionary mapping a number to the index of the most recent turn that number was spoken
            (if a number has never been spoken, it will not be a key of the dictionary)
    last_turn: the number most recently spoken
    i: the number corresponding to the current turn
    """
    spoken = i - 1 - history[last_turn] if last_turn in history else 0
    history[last_turn] = i - 1
    return history, spoken, i + 1


def _nth_number_spoken(history, last_turn, i, n):
    while i <= n:
        history, last_turn, i = _take_turn(history, last_turn, i)
    return last_turn


def solve_part_1(puzzle_input: list[str]):
    history, last_turn, i = parse_input(puzzle_input)
    return _nth_number_spoken(history, last_turn, i, 2020)


def solve_part_2(puzzle_input: list[str]):
    history, last_turn, i = parse_input(puzzle_input)
    return _nth_number_spoken(history, last_turn, i, 30000000)
