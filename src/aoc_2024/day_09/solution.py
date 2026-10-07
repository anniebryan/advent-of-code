"""
Advent of Code 2024
Day 9: Disk Fragmenter
"""

from collections import deque

from aoc_utils import IntRangeSet


def parse_input(puzzle_input: list[str], part_2: bool) -> deque:
    disk_map_queue = deque()
    is_file = True
    for i, ch in enumerate(puzzle_input[0]):
        if is_file:
            if part_2:
                disk_map_queue.append((int(ch), str(int(i / 2))))
            else:
                for _ in range(int(ch)):
                    disk_map_queue.append(str(int(i / 2)))
        else:
            if part_2:
                disk_map_queue.append((int(ch), "."))
            else:
                for _ in range(int(ch)):
                    disk_map_queue.append(".")
        is_file = not is_file
    return disk_map_queue


def _move_file_blocks_part_1(disk_map_queue: deque) -> deque:
    disk_map_stack = disk_map_queue.copy()
    res = deque()
    while disk_map_stack:
        file_id = disk_map_queue.popleft()
        disk_map_stack.popleft()
        if file_id == ".":
            if not disk_map_stack:
                break
            end_file_id = disk_map_stack.pop()
            while end_file_id == ".":
                if not disk_map_stack:
                    break
                end_file_id = disk_map_stack.pop()
            res.append(end_file_id)
        else:
            res.append(file_id)
    return res


def _move_file_blocks_part_2(disk_map_queue: deque) -> deque:
    ix_to_file_id = {}
    empty_ranges = IntRangeSet()
    stack_to_insert = deque()

    i = 0
    while disk_map_queue:
        (length, file_id) = disk_map_queue.popleft()
        if file_id == ".":
            empty_ranges.add_range(i, length - 1)
        else:
            stack_to_insert.append((i, length, file_id))
            for j in range(length):
                ix_to_file_id[i + j] = file_id
        i += length
    total_len = i

    while stack_to_insert:
        (start_ix, ins_length, ins_file_id) = stack_to_insert.pop()
        ix = empty_ranges.min_val_with_length(ins_length - 1)
        if ix is not None and ix < start_ix:
            empty_ranges.remove_range(ix, ins_length - 1)
            for j in range(ins_length):
                ix_to_file_id[ix + j] = ins_file_id
                del ix_to_file_id[start_ix + j]

    res_queue = deque()
    for ix in range(total_len):
        if ix in ix_to_file_id:
            res_queue.append(ix_to_file_id[ix])
        else:
            res_queue.append(".")
    return res_queue


def _calc_checksum(res: deque) -> int:
    tot, ix = 0, 0
    while res:
        file_id = res.popleft()
        if file_id != ".":
            tot += ix * int(file_id)
        ix += 1
    return tot


def solve_part_1(puzzle_input: list[str]):
    disk_map_queue = parse_input(puzzle_input, False)
    res = _move_file_blocks_part_1(disk_map_queue)
    return _calc_checksum(res)


def solve_part_2(puzzle_input: list[str]):
    disk_map_queue = parse_input(puzzle_input, True)
    res = _move_file_blocks_part_2(disk_map_queue)
    return _calc_checksum(res)
