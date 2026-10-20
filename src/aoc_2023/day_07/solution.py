"""
Advent of Code 2023
Day 7: Camel Cards
"""

from collections import Counter
from functools import cmp_to_key
from typing import Callable


def parse_input(puzzle_input: list[str]) -> list[tuple[list[str], int]]:
    hands = []
    for line in puzzle_input:
        hand, bid = line.split()
        hands.append(([c for c in hand], int(bid)))
    return hands


def _get_type(cards: Counter) -> int:
    """
    Return an integer between 0-6 (inclusive), corresponding to the hand's type.
    Higher values correspond to better types.
    """
    if len(cards) == 1:  # 5 of a kind
        return 6
    if len(cards) == 2:
        if 4 in cards.values():  # 4 of a kind
            return 5
        else:  # full house
            return 4
    if 3 in cards.values():  # 3 of a kind
        return 3
    if Counter(cards.values()) == {2: 2, 1: 1}:  # 2 pair
        return 2
    if Counter(cards.values()) == {2: 1, 1: 3}:  # 1 pair
        return 1
    return 0


def _get_best_type(cards: Counter) -> int:
    if "J" not in cards:
        return _get_type(cards)
    num_j = cards["J"]
    if len(cards) in {1, 2}:  # 5 of a kind
        return 6
    if len(cards) == 3:
        if (4 - num_j) in cards.values():  # 4 of a kind
            return 5
        if (3 - num_j) in cards.values():  # full house
            return 4
        if (2 - num_j) in cards.values():  # full house
            return 4
    if len(cards) == 4:
        if (3 - num_j) in cards.values():  # 3 of a kind
            return 3
        if (2 - num_j) in cards.values():  # 2 pair
            return 2
    if len(cards) == 5:  # 1 pair
        return 1
    return 0


def _compare_hands(
        hand_1: tuple[list[str], int],
        hand_2: tuple[list[str], int],
        type_fn: Callable[[Counter], int],
        card_values: dict[str, int],
) -> int:

    cards_1, cards_2 = hand_1[0], hand_2[0]
    counter_1, counter_2 = Counter(cards_1), Counter(cards_2)

    type_1, type_2 = type_fn(counter_1), type_fn(counter_2)
    if type_1 != type_2:
        return type_1 - type_2

    for i in range(5):
        if cards_1[i] != cards_2[i]:
            return card_values[cards_1[i]] - card_values[cards_2[i]]

    raise ValueError(f"Could not determine order between {cards_1} and {cards_2}")


def _calc_total_winnings(hands: list[tuple[list[str], int]], key: Callable) -> int:
    total_winnings = 0
    for i, (_, bid) in enumerate(sorted(hands, key=key)):
        total_winnings += bid * (i + 1)
    return total_winnings


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    hands = parse_input(puzzle_input)
    card_str = "J23456789TQKA" if part_2 else "23456789TJQKA"
    card_values = {ch: ix for ix, ch in enumerate(card_str)}
    type_fn = _get_best_type if part_2 else _get_type
    key = cmp_to_key(lambda x, y: _compare_hands(x, y, type_fn, card_values))  # pyright: ignore[reportArgumentType]
    return _calc_total_winnings(hands, key)


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
