"""
Advent of Code 2016
Day 5: How About a Nice Game of Chess?
"""

import hashlib


def _md5_hash(s: str) -> str:
    return hashlib.md5(s.encode()).hexdigest()


def _get_next_hash(door_id: str, index: int) -> tuple[int, str]:
    while True:
        hash_output = _md5_hash(f"{door_id}{index}")
        if hash_output.startswith("00000"):
            return index, hash_output
        index += 1


def parse_input(puzzle_input: list[str]) -> str:
    return puzzle_input[0].strip()


def solve_part_1(puzzle_input: list[str]):
    door_id = parse_input(puzzle_input)
    password = []
    index = 0
    while len(password) < 8:
        index, hash_output = _get_next_hash(door_id, index)
        password.append(hash_output[5])
        index += 1
    return "".join(password)


def solve_part_2(puzzle_input: list[str]):
    door_id = parse_input(puzzle_input)
    password = [None] * 8
    index = 0
    while None in password:
        index, hash_output = _get_next_hash(door_id, index)
        pos = hash_output[5]
        if pos in "01234567":
            pos = int(pos)
            if password[pos] is None:
                password[pos] = hash_output[6]  # type: ignore
        index += 1
    return "".join(password[i] for i in range(8))  # type: ignore
