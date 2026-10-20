"""
Advent of Code 2024
Day 17: Chronospatial Computer
"""

import regex as re


def parse_input(puzzle_input: list[str]) -> tuple[int, int, int, list[int]]:
    reg_a = int(puzzle_input[0].removeprefix("Register A: "))
    reg_b = int(puzzle_input[1].removeprefix("Register B: "))
    reg_c = int(puzzle_input[2].removeprefix("Register C: "))
    prog = [int(d) for d in puzzle_input[4].removeprefix("Program: ").split(",")]
    return reg_a, reg_b, reg_c, prog


def _combo(operand: int, reg_a: int, reg_b: int, reg_c: int) -> int:
    if 0 <= operand <= 3:
        return operand
    if operand == 4:
        return reg_a
    if operand == 5:
        return reg_b
    if operand == 6:
        return reg_c
    raise ValueError(f"Unexpected {operand=}")


def _execute_instruction(
        reg_a: int,
        reg_b: int,
        reg_c: int,
        i: int,
        opcode: int,
        operand: int,
) -> tuple[int, int, int, int, int | None]:
    inst_pointer = i + 2
    output = None

    if opcode == 0:  # adv
        reg_a = int(reg_a / (2 ** _combo(operand, reg_a, reg_b, reg_c)))
    elif opcode == 1:  # bxl
        reg_b = reg_b ^ operand
    elif opcode == 2:  # bst
        reg_b = _combo(operand, reg_a, reg_b, reg_c) % 8
    elif opcode == 3:  # jnz
        if reg_a != 0:
            inst_pointer = operand
    elif opcode == 4:  # bxc
        reg_b = reg_b ^ reg_c
    elif opcode == 5:  # out
        output = _combo(operand, reg_a, reg_b, reg_c) % 8
    elif opcode == 6:  # bdv
        reg_b = int(reg_a / (2 ** _combo(operand, reg_a, reg_b, reg_c)))
    elif opcode == 7:  # cdv
        reg_c = int(reg_a / (2 ** _combo(operand, reg_a, reg_b, reg_c)))
    else:
        raise ValueError(f"Unexpected {opcode=}")

    return reg_a, reg_b, reg_c, inst_pointer, output


def _run_program(reg_a: int, reg_b: int, reg_c: int, prog: list[int]) -> list[int]:
    all_outputs = []
    i = 0
    while i < len(prog):
        reg_a, reg_b, reg_c, i, output = _execute_instruction(reg_a, reg_b, reg_c, i, prog[i], prog[i + 1])
        if output is not None:
            all_outputs.append(output)
    return all_outputs


def _min_reg_a(reg_a: int, reg_b: int, reg_c: int, prog: list[int], prog_ix) -> int | None:
    if prog_ix < 0:
        return reg_a

    for digit in range(8):
        cand_reg_a = reg_a * 8 | digit
        i = 0
        while i < len(prog):
            cand_reg_a, reg_b, reg_c, i, output = _execute_instruction(cand_reg_a, reg_b, reg_c, i, prog[i], prog[i + 1])
            if output is not None:
                break

        if prog[prog_ix] == output:
            if (res := _min_reg_a(reg_a * 8 | digit, reg_a, reg_b, prog, prog_ix - 1)) is not None:
                return res

    return None


def solve_part_1(puzzle_input: list[str]) -> str:
    reg_a, reg_b, reg_c, prog = parse_input(puzzle_input)
    return ",".join(str(o) for o in _run_program(reg_a, reg_b, reg_c, prog))


def solve_part_2(puzzle_input: list[str]) -> int:
    _, reg_b, reg_c, prog = parse_input(puzzle_input)
    result = _min_reg_a(0, reg_b, reg_c, prog, len(prog) - 1)
    assert result is not None
    return result
