"""
Advent of Code 2021
Day 4: Giant Squid
"""

SIZE = 5

def _wins(marked: set[tuple[int, int]]) -> bool:
    row = any(all([(i, j) in marked for j in range(SIZE)]) for i in range(SIZE))
    col = any(all([(i, j) in marked for i in range(SIZE)]) for j in range(SIZE))
    return row or col


def _get_winning_board_num(has_won: list[bool], inverse: bool = False) -> int:
    for i, board in enumerate(has_won):
        if inverse and not board:
            return i
        if not inverse and board:
            return i
    raise ValueError("Winning board number not found")


def parse_input(puzzle_input: list[str]) -> tuple[list[int], dict[int, dict[int, tuple[int, int]]]]:
    input_numbers = [int(n) for n in puzzle_input[0].split(",")]

    boards: list[list[list[int]]] = []
    current_board: list[list[int]] = []
    for row in puzzle_input[2:]:
        if row == "":
            boards.append(current_board)
            current_board = []
        else:
            current_board.append([int(item) for item in row.split() if len(item) > 0])
    boards.append(current_board)

    input_boards: dict[int, dict[int, tuple[int, int]]] = {}
    for i, board in enumerate(boards):
        board_dict = {}
        for j, row in enumerate(board):
            for k, val in enumerate(row):
                board_dict[val] = (j, k)
        input_boards[i] = board_dict

    return input_numbers, input_boards


def solve_part_1(puzzle_input: list[str]) -> int:
    input_numbers, input_boards = parse_input(puzzle_input)
    num_boards = len(input_boards)

    marked_spaces: dict[int, set[tuple[int, int]]] = {i: set() for i in range(num_boards)}
    for num in input_numbers:
        for j in range(num_boards):
            if num in input_boards[j]:
                marked_spaces[j].add(input_boards[j][num])
        has_won = [_wins(marked_spaces[i]) for i in range(num_boards)]
        if any(has_won):
            winning_board_num = _get_winning_board_num(has_won)
            winning_board = {input_boards[winning_board_num][n]: n for n in input_boards[winning_board_num]}
            all_spaces = {(i, j) for i in range(SIZE) for j in range(SIZE)}
            unmarked = [winning_board[s] for s in all_spaces if s not in marked_spaces[winning_board_num]]
            return sum(unmarked) * num

    raise ValueError("Solution not found")


def solve_part_2(puzzle_input: list[str]) -> int:
    input_numbers, input_boards = parse_input(puzzle_input)
    num_boards = len(input_boards)

    marked_spaces = {i: set() for i in range(num_boards)}
    prev_has_won = [_wins(marked_spaces[i]) for i in range(num_boards)]
    for num in input_numbers:
        for j in range(num_boards):
            if num in input_boards[j]:
                marked_spaces[j].add(input_boards[j][num])
        has_won = [_wins(marked_spaces[i]) for i in range(num_boards)]
        if all(has_won) and not all(prev_has_won):
            winning_board_num = _get_winning_board_num(prev_has_won, inverse=True)
            winning_board = {input_boards[winning_board_num][n]: n for n in input_boards[winning_board_num]}
            all_spaces = {(i, j) for i in range(SIZE) for j in range(SIZE)}
            unmarked = [winning_board[s] for s in all_spaces if s not in marked_spaces[winning_board_num]]
            return sum(unmarked) * num
        else:
            prev_has_won = has_won

    raise ValueError("Solution not found")
