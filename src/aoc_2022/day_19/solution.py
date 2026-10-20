"""
Advent of Code 2022
Day 19: Not Enough Minerals
"""

import re
from collections import deque
from dataclasses import dataclass
from math import prod
from typing import Generator

REGEX_PATTERN = re.compile(
    r"Blueprint (?P<id>\d+): "
    r"Each ore robot costs (?P<ore_cost_ore>\d+) ore. "
    r"Each clay robot costs (?P<clay_cost_ore>\d+) ore. "
    r"Each obsidian robot costs (?P<obsidian_cost_ore>\d+) ore and (?P<obsidian_cost_clay>\d+) clay. "
    r"Each geode robot costs (?P<geode_cost_ore>\d+) ore and (?P<geode_cost_obsidian>\d+) obsidian.",
)


class Blueprint:
    def __init__(
            self,
            id: int,
            ore_cost_ore: int,
            clay_cost_ore: int,
            obsidian_cost_ore: int,
            obsidian_cost_clay: int,
            geode_cost_ore: int,
            geode_cost_obsidian: int,
    ):
        self.id = id
        self.ore_cost_ore = ore_cost_ore
        self.clay_cost_ore = clay_cost_ore
        self.obsidian_cost_ore = obsidian_cost_ore
        self.obsidian_cost_clay = obsidian_cost_clay
        self.geode_cost_ore = geode_cost_ore
        self.geode_cost_obsidian = geode_cost_obsidian


@dataclass(frozen=True)
class Inventory:
    ore: int
    clay: int
    obsidian: int
    geode: int

    def can_afford_ore_robot(self, blueprint: Blueprint) -> bool:
        return self.ore >= blueprint.ore_cost_ore

    def can_afford_clay_robot(self, blueprint: Blueprint) -> bool:
        return self.ore >= blueprint.clay_cost_ore

    def can_afford_obsidian_robot(self, blueprint: Blueprint) -> bool:
        return self.ore >= blueprint.obsidian_cost_ore and self.clay >= blueprint.obsidian_cost_clay

    def can_afford_geode_robot(self, blueprint: Blueprint) -> bool:
        return self.ore >= blueprint.geode_cost_ore and self.obsidian >= blueprint.geode_cost_obsidian

    def __add__(self, other: "Inventory") -> "Inventory":
        return Inventory(
            self.ore + other.ore,
            self.clay + other.clay,
            self.obsidian + other.obsidian,
            self.geode + other.geode,
        )

    def __sub__(self, other: "Inventory") -> "Inventory":
        return Inventory(
            self.ore - other.ore,
            self.clay - other.clay,
            self.obsidian - other.obsidian,
            self.geode - other.geode,
        )

    def buy_ore_robot(self, blueprint: Blueprint) -> "Inventory":
        if not self.can_afford_ore_robot(blueprint):
            raise ValueError
        return self - Inventory(blueprint.ore_cost_ore, 0, 0, 0)

    def buy_clay_robot(self, blueprint: Blueprint) -> "Inventory":
        if not self.can_afford_clay_robot(blueprint):
            raise ValueError
        return self - Inventory(blueprint.clay_cost_ore, 0, 0, 0)

    def buy_obsidian_robot(self, blueprint: Blueprint) -> "Inventory":
        if not self.can_afford_obsidian_robot(blueprint):
            raise ValueError
        return self - Inventory(blueprint.obsidian_cost_ore, blueprint.obsidian_cost_clay, 0, 0)

    def buy_geode_robot(self, blueprint: Blueprint) -> "Inventory":
        if not self.can_afford_geode_robot(blueprint):
            raise ValueError
        return self - Inventory(blueprint.geode_cost_ore, 0, blueprint.geode_cost_obsidian, 0)

    def neighbors(
            self,
            blueprint: Blueprint,
            robots: "Inventory",
            prev_skipped: tuple[bool, bool, bool],
            time_remaining: int,
    ) -> Generator[tuple["Inventory", "Inventory", tuple[bool, bool, bool], int]]:

        (skipped_obsidian, skipped_clay, skipped_ore) = prev_skipped

        can_afford_ore = self.can_afford_ore_robot(blueprint)
        can_afford_clay = self.can_afford_clay_robot(blueprint)
        can_afford_obsidian = self.can_afford_obsidian_robot(blueprint)
        can_afford_geode = self.can_afford_geode_robot(blueprint)

        # option 1: buy nothing
        if time_remaining == 1 or not can_afford_geode:
            new_materials = self + robots
            new_robots = robots
            skipped = (can_afford_obsidian, can_afford_clay, can_afford_ore)
            yield (new_materials, new_robots, skipped, time_remaining - 1)

        # option 2: buy geode robot
        if time_remaining > 1 and can_afford_geode:
            new_materials = (self + robots).buy_geode_robot(blueprint)
            new_robots = robots + Inventory(0, 0, 0, 1)
            skipped = (False, False, False)
            yield (new_materials, new_robots, skipped, time_remaining - 1)

        # option 3: buy obsidian robot
        if (
            time_remaining > 2
            and can_afford_obsidian
            and not skipped_obsidian
            and not can_afford_geode
            and robots.obsidian < blueprint.geode_cost_obsidian
        ):
            new_materials = (self + robots).buy_obsidian_robot(blueprint)
            new_robots = robots + Inventory(0, 0, 1, 0)
            skipped = (False, False, False)
            yield (new_materials, new_robots, skipped, time_remaining - 1)

        # option 4: buy clay robot
        if (
            time_remaining > 3
            and can_afford_clay
            and not skipped_clay
            and not can_afford_geode
            and not can_afford_obsidian
            and robots.clay < blueprint.obsidian_cost_clay
        ):
            new_materials = (self + robots).buy_clay_robot(blueprint)
            new_robots = robots + Inventory(0, 1, 0, 0)
            skipped = (False, False, False)
            yield (new_materials, new_robots, skipped, time_remaining - 1)

        # option 5: buy ore robot
        if (
            time_remaining > 2
            and can_afford_ore
            and not skipped_ore
            and not can_afford_geode
            and not can_afford_obsidian
            and robots.ore
            < max(
                blueprint.ore_cost_ore,
                blueprint.clay_cost_ore,
                blueprint.obsidian_cost_ore,
                blueprint.geode_cost_ore,
            )
        ):
            new_materials = (self + robots).buy_ore_robot(blueprint)
            new_robots = robots + Inventory(1, 0, 0, 0)
            skipped = (False, False, False)
            yield (new_materials, new_robots, skipped, time_remaining - 1)


def parse_input(puzzle_input: list[str], part_2: bool) -> list[Blueprint]:
    blueprints: list[Blueprint] = []
    for row in puzzle_input:
        match = re.match(REGEX_PATTERN, row)
        assert match is not None
        blueprint = Blueprint(
            int(match.group("id")),
            int(match.group("ore_cost_ore")),
            int(match.group("clay_cost_ore")),
            int(match.group("obsidian_cost_ore")),
            int(match.group("obsidian_cost_clay")),
            int(match.group("geode_cost_ore")),
            int(match.group("geode_cost_obsidian")),
        )
        blueprints.append(blueprint)
        if part_2 and len(blueprints) == 3:
            break
    return blueprints


def _max_num_geodes(blueprint: Blueprint, materials: Inventory, robots: Inventory, total_time: int) -> int:
    queue = deque()
    seen = set()

    init_skipped = (False,) * 3
    key = (materials, robots, init_skipped, total_time)
    queue.append(([], key))
    seen.add(key)

    max_geodes = 0
    while queue:
        prev, (materials, robots, skipped, t) = queue.popleft()

        if t == 0:
            if (g := materials.geode) > max_geodes:
                max_geodes = g
            continue

        for neighbor in materials.neighbors(blueprint, robots, skipped, t):
            if neighbor not in seen:
                queue.append((prev + [neighbor], neighbor))
                seen.add(key)

    return max_geodes


def _solve(puzzle_input: list[str], part_2: bool) -> int:
    blueprints = parse_input(puzzle_input, part_2)
    total_time = 32 if part_2 else 24
    init_materials = Inventory(0, 0, 0, 0)
    init_robots = Inventory(1, 0, 0, 0)

    results: list[int] = []
    for blueprint in blueprints:
        max_geodes = _max_num_geodes(blueprint, init_materials, init_robots, total_time)
        results.append(max_geodes * (1 if part_2 else blueprint.id))

    return prod(results) if part_2 else sum(results)


def solve_part_1(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, False)


def solve_part_2(puzzle_input: list[str]) -> int:
    return _solve(puzzle_input, True)
