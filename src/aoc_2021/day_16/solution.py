"""
Advent of Code 2021
Day 16: Packet Decoder
"""

from typing import Callable


def parse_input(puzzle_input: list[str]) -> str:
    return puzzle_input[0].strip()


def _hex_to_bin(hex_char: str) -> str:
    return bin(int(hex_char, 16))[2:].zfill(4)


def _bit_str(hex_str: str) -> str:
    return "".join(_hex_to_bin(char) for char in hex_str)


def _get_op(type_id: int) -> Callable[[int, int], int]:
    if type_id == 0:  # sum
        return lambda x, y: x + y
    elif type_id == 1:  # product
        return lambda x, y: x * y
    elif type_id == 2:  # minimum
        return lambda x, y: min(x, y)
    elif type_id == 3:  # maximum
        return lambda x, y: max(x, y)
    elif type_id == 5:  # greater than
        return lambda x, y: 1 if x > y else 0
    elif type_id == 6:  # less than
        return lambda x, y: 1 if x < y else 0
    else:  # equal to
        return lambda x, y: 1 if x == y else 0


def _decode_literal(version: int, s: str) -> tuple[int, int, str]:
    literal_val = ""
    i = 6
    while s[i] != "0":  # last bit
        literal_val += s[i + 1 : i + 5]
        i += 5
    literal_val += s[i + 1 : i + 5]
    return version, int(literal_val, 2), s[i + 5:]


def _decode_total_length_type(version: int, s: str, op: Callable[[int, int], int]) -> tuple[int, int, str]:
    total_length = int(s[7:22], 2)
    remaining = s[22 : 22 + total_length]
    version_sum = version
    accum_val = None
    while remaining:
        version, val, remaining = _decode_packet(remaining)
        accum_val = val if accum_val is None else op(accum_val, val)
        version_sum += version
    assert accum_val is not None
    return version_sum, accum_val, s[22 + total_length:]


def _decode_num_subpackets_type(version: int, s: str, op: Callable[[int, int], int]) -> tuple[int, int, str]:
    num_sub_packets = int(s[7:18], 2)
    remaining = s[18:]
    version_sum = version
    accum_val = None
    for _ in range(num_sub_packets):
        version, val, remaining = _decode_packet(remaining)
        accum_val = val if accum_val is None else op(accum_val, val)
        version_sum += version
    assert accum_val is not None
    return version_sum, accum_val, remaining


def _decode_packet(s: str) -> tuple[int, int, str]:
    version = int(s[:3], 2)
    type_id = int(s[3:6], 2)
    if type_id == 4:  # literal
        return _decode_literal(version, s)
    else:  # operator
        op = _get_op(type_id)
        length_type_id = int(s[6])
        if length_type_id == 0:
            return _decode_total_length_type(version, s, op)
        else:
            return _decode_num_subpackets_type(version, s, op)


def solve_part_1(puzzle_input: list[str]) -> int:
    hex_str = parse_input(puzzle_input)
    return _decode_packet(_bit_str(hex_str))[0]


def solve_part_2(puzzle_input: list[str]) -> int:
    hex_str = parse_input(puzzle_input)
    return _decode_packet(_bit_str(hex_str))[1]
