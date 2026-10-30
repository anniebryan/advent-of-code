"""
Advent of Code 2018
Day 14: Chocolate Charts
"""

def parse_input(puzzle_input: list[str]) -> int:
    return int(puzzle_input[0])


def solve_part_1(puzzle_input: list[str]):
    num_recipes = parse_input(puzzle_input)
    recipes: list[int] = [3, 7]
    ix_0, ix_1 = 0, 1
    while len(recipes) < num_recipes + 10:
        new_recipe = recipes[ix_0] + recipes[ix_1]
        recipes.extend([int(ch) for ch in str(new_recipe)])
        ix_0 = (ix_0 + 1 + recipes[ix_0]) % len(recipes)
        ix_1 = (ix_1 + 1 + recipes[ix_1]) % len(recipes)
    return "".join(str(recipes[num_recipes + i]) for i in range(10))


def solve_part_2(puzzle_input: list[str]):
    target_sequence = str(parse_input(puzzle_input))
    recipes: list[int] = [3, 7]
    ix_0, ix_1 = 0, 1
    recipe_substrings: set[str] = set()
    curr_substring: list[str] = []
    while target_sequence not in recipe_substrings:
        new_recipe = [int(ch) for ch in str(recipes[ix_0] + recipes[ix_1])]
        recipes.extend(new_recipe)
        ix_0 = (ix_0 + 1 + recipes[ix_0]) % len(recipes)
        ix_1 = (ix_1 + 1 + recipes[ix_1]) % len(recipes)
        for ch in new_recipe:
            if len(curr_substring) == len(target_sequence):
                curr_substring = curr_substring[1:]
            curr_substring.append(str(ch))
            recipe_substrings.add("".join(curr_substring))
    return "".join(str(d) for d in recipes).index(target_sequence)
