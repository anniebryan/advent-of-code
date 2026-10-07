"""
Advent of Code 2020
Day 14: Docking Data
"""


def parse_input(puzzle_input: list[str]) -> tuple[dict[int, dict[int, str]], list[bool], dict[int, tuple[str, str]]]:
    masks = {}
    index_is_mask = []
    memory_allocations = {}
    for i, line in enumerate(puzzle_input):
        if line[:4] == "mask":
            masks[i] = _get_mask(line)
            index_is_mask.append(True)
        else:
            index_is_mask.append(False)
            address, value = line.split()[0][4:-1], line.split()[2]
            memory_allocations[i] = (address, value)
    return masks, index_is_mask, memory_allocations


def _binary(n):
    return str(bin(int(n)))[2:]


def _base_10(n):
    return int(n, 2)


def _get_mask(line):
    return {i: char for i, char in enumerate(line.split()[2][::-1])}


def _get_memory_values(address, value, mask, part_one):
    if part_one:
        address = int(address)
        value = _base_10(_apply_mask(_binary(value), mask, True))
    else:
        address = _get_all_addresses(_apply_mask(_binary(address), mask, False))
        value = int(value)
    return (address, value)


def _apply_mask(s, mask, part_one):
    new_s = ""
    for i in range(max(mask) + 1):
        if part_one:
            if mask[i] in {"0", "1"}:
                new_s += mask[i]
            else:
                new_s += "0" if i >= len(s) else s[len(s) - 1 - i]
        else:
            if mask[i] == "0":
                new_s += "0" if i >= len(s) else s[len(s) - 1 - i]
            else:
                new_s += mask[i]
    return new_s[::-1]


def _get_all_addresses(s):
    addresses = {s}
    x_indices = [i for i, c in enumerate(s) if c == "X"]
    for i in x_indices:
        new_addresses = set()
        for a in addresses:
            for c in {"0", "1"}:
                new_addresses.add(a[:i] + c + a[i + 1 :])
        addresses = new_addresses
    return {_base_10(a) for a in addresses}


def _process_program(masks, index_is_mask, memory_allocations, part_one):
    memory = {}
    mask = {}
    for i, is_mask in enumerate(index_is_mask):
        if is_mask:
            mask = masks[i]
        else:
            address, value = memory_allocations[i]
            key, val = _get_memory_values(address, value, mask, part_one)
            if part_one:
                memory[key] = val
            else:
                assert isinstance(key, set)
                for k in key:
                    memory[k] = val
    return memory


def solve_part_1(puzzle_input: list[str]):
    masks, index_is_mask, memory_allocations = parse_input(puzzle_input)
    memory = _process_program(masks, index_is_mask, memory_allocations, True)
    return sum(memory.values())


def solve_part_2(puzzle_input: list[str]):
    masks, index_is_mask, memory_allocations = parse_input(puzzle_input)
    memory = _process_program(masks, index_is_mask, memory_allocations, False)
    return sum(memory.values())
