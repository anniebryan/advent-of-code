"""
Advent of Code 2016
Day 4: Security Through Obscurity
"""

import re
from collections import Counter


class Room:
    def __init__(self, name: str, sector_id: int, checksum: str):
        self.name = name
        self.sector_id = sector_id
        self.checksum = checksum

    def is_real(self) -> bool:
        counts = Counter(self.name.replace("-", ""))
        sorted_counts = sorted(counts.most_common(), key=lambda x: (-x[1], x[0]))
        expected_checksum = "".join([t[0] for t in sorted_counts[:5]])
        return expected_checksum == self.checksum

    def real_name(self) -> str:
        words = self.name.split("-")
        decrypted_words = []
        for word in words:
            decrypted_chars = []
            for char in word:
                decrypted_char = chr(((ord(char) - ord("a") + self.sector_id) % 26) + ord("a"))
                decrypted_chars.append(decrypted_char)
            decrypted_words.append("".join(decrypted_chars))
        return " ".join(decrypted_words)


def parse_input(puzzle_input: list[str]) -> list[Room]:
    rooms = []
    for line in puzzle_input:
        match = re.match(r'([a-zA-Z-]+)-(\d+)\[(\w+)\]', line)
        if match is None:
            raise ValueError(f"Invalid input line: {line}")
        name, sector_id, checksum = match.groups()
        rooms.append(Room(name, int(sector_id), checksum))
    return rooms


def solve_part_1(puzzle_input: list[str]) -> int:
    rooms = parse_input(puzzle_input)
    real_sector_ids = []
    for room in rooms:
        if room.is_real():
            real_sector_ids.append(room.sector_id)
    return sum(real_sector_ids)


def solve_part_2(puzzle_input: list[str]) -> int | None:
    rooms = parse_input(puzzle_input)
    for room in rooms:
        if room.real_name() == "northpole object storage":
            return room.sector_id
    return None
