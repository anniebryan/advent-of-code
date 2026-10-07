"""
Advent of Code 2020
Day 18: Operation Order
"""


def parse_input(puzzle_input: list[str]) -> list[str]:
    return puzzle_input


def _process_parens(exp, i, add_first):
    num_parens, j = 1, i

    while num_parens != 0:
        j += 1
        if exp[j] == "(":
            num_parens += 1
        if exp[j] == ")":
            num_parens -= 1

    prefix = exp[:i]
    suffix = exp[j + 1 :]
    return _evaluate_expression(prefix + _evaluate_expression(exp[i + 1 : j], add_first) + suffix, add_first)


def _process_addition(exp, i):
    vals = exp.split()
    first_val, second_val = int(vals[i - 1]), int(vals[i + 1])

    prefix = " ".join(vals[: i - 1])
    suffix = " ".join(vals[i + 2 :])
    return _evaluate_expression(" ".join([prefix, str(first_val + second_val), suffix]), True)


def _evaluate_expression(exp, add_first):
    if len(exp.split()) == 1:
        return exp
    if "(" in exp:
        return _process_parens(exp, exp.find("("), add_first)
    if add_first and "+" in exp:
        return _process_addition(exp, exp.split().index("+"))

    split_vals = exp.split()
    first_val, op, second_val = int(split_vals[0]), split_vals[1], int(split_vals[2])
    rest = " ".join(split_vals[3:])
    if op == "+":
        return _evaluate_expression(" ".join([str(first_val + second_val), rest]), add_first)
    if op == "*":
        return _evaluate_expression(" ".join([str(first_val * second_val), rest]), add_first)
    raise ValueError(f"Invalid operator: {op}")


def solve_part_1(puzzle_input: list[str]):
    exps = parse_input(puzzle_input)
    return sum(int(_evaluate_expression(exp, False)) for exp in exps)


def solve_part_2(puzzle_input: list[str]):
    exps = parse_input(puzzle_input)
    return sum(int(_evaluate_expression(exp, True)) for exp in exps)
