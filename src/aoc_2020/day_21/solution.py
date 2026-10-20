"""
Advent of Code 2020
Day 21: Allergen Assessment
"""


def parse_input(puzzle_input: list[str]) -> tuple[set[str], list[tuple[list[str], list[str]]], dict[str, set[str]]]:
    all_ingredients: set[str] = set()
    food_list: list[tuple[list[str], list[str]]] = []
    all_allergens: set[str] = set()

    for food in puzzle_input:
        ingredients, allergens = food.split(" (contains ")
        all_ingredients |= set(ingredients.split())
        all_allergens |= set(allergens[:-1].split(", "))
        food_list.append((ingredients.split(), allergens[:-1].split(", ")))

    allergen_map: dict[str, set[str]] = {a: all_ingredients for a in all_allergens}
    for ingredients, allergens in food_list:
        for a in allergens:
            allergen_map[a] = {i for i in allergen_map[a] if i in ingredients}

    return all_ingredients, food_list, allergen_map


def _get_assignments(allergen_map: dict[str, set[str]]) -> dict[str, str]:
    assignments: dict[str, str] = {}
    while len(allergen_map) > 0:
        allergen, _ = min(allergen_map.items(), key=lambda t: len(t[1]))
        ingredient = next(iter(allergen_map[allergen]))
        assignments[allergen] = ingredient
        del allergen_map[allergen]
        for allergen in allergen_map:
            allergen_map[allergen] = {ing for ing in allergen_map[allergen] if ing != ingredient}
    return assignments


def solve_part_1(puzzle_input: list[str]) -> int:
    all_ingredients, food_list, allergen_map = parse_input(puzzle_input)
    allergen_ingredients = set(a for s in allergen_map.values() for a in s)
    impossible_ingredients = all_ingredients - allergen_ingredients
    return len([i for ingredients, _ in food_list for i in ingredients if i in impossible_ingredients])


def solve_part_2(puzzle_input: list[str]) -> str:
    _, _, allergen_map = parse_input(puzzle_input)
    assignments = _get_assignments(allergen_map)
    return ",".join(assignments[a] for a in sorted(assignments))
