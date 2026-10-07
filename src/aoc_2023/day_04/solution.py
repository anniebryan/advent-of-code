"""
Advent of Code 2023
Day 4: Scratchcards
"""

import regex as re


def get_num_matches(winning_numbers: set[int], numbers_you_have: set[int]) -> int:
    return len(winning_numbers & numbers_you_have)


def parse_input(puzzle_input: list[str]) -> list[tuple[int, set[int], set[int]]]:
    cards = []
    pattern = r'Card( *)(?P<card_num>\d+): (?P<winning_numbers>.*) \| (?P<numbers_you_have>.*)'
    for line in puzzle_input:
        match = re.match(pattern, line)
        assert match is not None
        card_num = int(match.group('card_num'))
        winning_numbers = set([int(n) for n in match.group('winning_numbers').split()])
        numbers_you_have = set([int(n) for n in match.group('numbers_you_have').split()])
        cards.append((card_num, winning_numbers, numbers_you_have))
    return cards


def solve_part_1(puzzle_input: list[str]):
    cards = parse_input(puzzle_input)
    points = []
    for (_, winning_numbers, numbers_you_have) in cards:
        num_winners = get_num_matches(winning_numbers, numbers_you_have)
        num_points = 0 if num_winners == 0 else 2 ** (num_winners - 1)
        points.append(num_points)
    return sum(points)


def solve_part_2(puzzle_input: list[str]):
    cards = parse_input(puzzle_input)

    all_card_nums = set(card_num for (card_num, _, _) in cards)
    copies = {card_num: 1 for card_num in all_card_nums}

    for (card_num, winning_numbers, numbers_you_have) in cards:
        num_winners = get_num_matches(winning_numbers, numbers_you_have)
        for i in range(num_winners):
            copy_card_num = card_num + i + 1
            if copy_card_num in copies:
                copies[copy_card_num] += copies[card_num]
    
    return sum(copies.values())
