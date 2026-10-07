"""
Advent of Code 2020
Day 16: Ticket Translation
"""

from math import prod


def parse_input(puzzle_input: list[str]) -> tuple[dict[str, set[int]], list[int], list[list[int]]]:
    i = puzzle_input.index("")
    fields = _process_fields(puzzle_input[:i])
    tickets = puzzle_input[i + 1 :]
    i = tickets.index("")
    my_ticket = _process_tickets(tickets[1:i])[0]
    nearby_tickets = _process_tickets(tickets[i + 2 :])
    return fields, my_ticket, nearby_tickets


def _process_fields(ls):
    fields = {}
    for field in ls:
        vals = set()
        name, nums = field.split(": ")
        for n in nums.split()[0::2]:
            low, high = n.split("-")
            vals |= {i for i in range(int(low), int(high) + 1)}
        fields[name] = vals
    return fields


def _process_tickets(ls):
    return [[int(i) for i in ticket.split(",")] for ticket in ls]


def _all_valid(ticket, all_values):
    for val in ticket:
        if val not in all_values:
            return False
    return True


def _get_invalid_values(fields, nearby_tickets):
    all_values = {n for s in fields.values() for n in s}
    for ticket in nearby_tickets:
        for val in ticket:
            if val not in all_values:
                yield val


def _get_valid_tickets(fields, nearby_tickets):
    all_values = {n for s in fields.values() for n in s}
    return fields, [ticket for ticket in nearby_tickets if _all_valid(ticket, all_values)]


def _get_potential_order(fields, nearby_tickets):
    fields, valid_tickets = _get_valid_tickets(fields, nearby_tickets)
    field_names = set(fields.keys())
    potential_orders = {i: field_names for i in range(len(valid_tickets[0]))}
    for ticket in valid_tickets:
        for i in range(len(ticket)):
            potential_orders[i] = {name for name in potential_orders[i] if ticket[i] in fields[name]}
    return potential_orders


def _get_field_order(fields, nearby_tickets):
    final_order = {}
    potential_orders = _get_potential_order(fields, nearby_tickets)
    while potential_orders:
        removed_i = set()
        fields_to_remove = set()
        for i in potential_orders:
            if len(potential_orders[i]) == 1:
                removed_i.add(i)
                field = next(iter(potential_orders[i]))
                final_order[i] = field
                fields_to_remove.add(field)
        for i in removed_i:
            if i in potential_orders:
                del potential_orders[i]
        for i in potential_orders:
            potential_orders[i] = {field for field in potential_orders[i] if field not in fields_to_remove}
    return final_order


def _get_values_starting_with(fields, my_ticket, nearby_tickets, word):
    final_order = _get_field_order(fields, nearby_tickets)
    field_names = fields.keys()
    n = len(word)
    field_names_starting = {name for name in field_names if name[:n] == word}
    for i in range(len(my_ticket)):
        if final_order[i] in field_names_starting:
            yield my_ticket[i]


def solve_part_1(puzzle_input: list[str]):
    fields, _, nearby_tickets = parse_input(puzzle_input)
    return sum(_get_invalid_values(fields, nearby_tickets))


def solve_part_2(puzzle_input: list[str]):
    fields, my_ticket, nearby_tickets = parse_input(puzzle_input)
    return prod(_get_values_starting_with(fields, my_ticket, nearby_tickets, "departure"))
