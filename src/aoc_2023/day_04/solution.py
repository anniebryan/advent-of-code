"""
Advent of Code 2023
Day 4: Scratchcards
"""

import regex as re

REGEX_PATTERN = re.compile(r"Card( *)(?P<card_num>\d+): (?P<winning_numbers>.*) \| (?P<numbers_you_have>.*)")


class Card:
    def __init__(self, card_num: int, winning_numbers: set[int], numbers_you_have: set[int]):
        self.card_num = card_num
        self.winning_numbers = winning_numbers
        self.numbers_you_have = numbers_you_have

    @classmethod
    def from_line(cls, line: str) -> "Card":
        match = re.match(REGEX_PATTERN, line)
        assert match is not None
        card_num = int(match.group("card_num"))
        winning_numbers = set(int(n) for n in match.group("winning_numbers").split())
        numbers_you_have = set(int(n) for n in match.group("numbers_you_have").split())
        return Card(card_num, winning_numbers, numbers_you_have)

    def num_winners(self) -> int:
        return len(self.winning_numbers & self.numbers_you_have)


def parse_input(puzzle_input: list[str]) -> list[Card]:
    cards: list[Card] = []
    for line in puzzle_input:
        cards.append(Card.from_line(line))
    return cards


def solve_part_1(puzzle_input: list[str]) -> int:
    cards = parse_input(puzzle_input)

    num_points = 0
    for card in cards:
        if (num_winners := card.num_winners()) != 0:
            num_points += 2 ** (num_winners - 1)
    return num_points


def solve_part_2(puzzle_input: list[str]) -> int:
    cards = parse_input(puzzle_input)

    all_card_nums: set[int] = set(card.card_num for card in cards)
    copies: dict[int, int] = {card_num: 1 for card_num in all_card_nums}

    for card in cards:
        for i in range(card.num_winners()):
            if (copy_card_num := card.card_num + i + 1) in copies:
                copies[copy_card_num] += copies[card.card_num]
    return sum(copies.values())
