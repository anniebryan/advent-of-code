"""
Advent of Code 2022
Day 7: No Space Left On Device
"""

from typing import Generator

from aoc_utils import Directory


def parse_input(puzzle_input: list[str]) -> Directory:
    root_directory = Directory("/", None)
    current_directory = root_directory
    listing_files = False
    for row in puzzle_input[1:]:
        args = row.split(" ")
        if args[0] == "$":  # is a command
            command = args[1]
            if command == "cd":  # change directory
                directory_name = args[2]
                if directory_name == "..":  # move to parent
                    current_directory = current_directory.parent
                    assert isinstance(current_directory, Directory)
                else:
                    assert current_directory.has_child_directory(directory_name)
                    current_directory = current_directory.get_child_directory(directory_name)
            elif command == "ls":  # list contents
                listing_files = True
            else:
                print(f"unknown command: {command} not in cd, ls")
        else:
            assert listing_files
            if args[0] == "dir":
                directory_name = args[1]
                current_directory.add_directory(directory_name)
            else:
                file_size = int(args[0])
                file_name = args[1]
                current_directory.add_file(file_name, file_size)
    return root_directory


def _all_directory_sizes(directory: Directory) -> Generator[int]:
    yield directory.total_size()
    for child in directory.contents:
        if isinstance(child, Directory):
            yield from _all_directory_sizes(child)


def solve_part_1(puzzle_input: list[str]) -> int:
    filesystem = parse_input(puzzle_input)
    max_size = 100000
    return sum(s for s in _all_directory_sizes(filesystem) if s <= max_size)


def solve_part_2(puzzle_input: list[str]) -> int:
    filesystem = parse_input(puzzle_input)
    disk_space = 70000000
    space_needed = 30000000
    total_space_occupied = filesystem.total_size()
    return min(s for s in _all_directory_sizes(filesystem) if total_space_occupied - s <= disk_space - space_needed)
