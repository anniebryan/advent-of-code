"""
Advent of Code 2017
Day 20: Particle Swarm
"""

import re
from collections import defaultdict

REGEX_PATTERN = re.compile(r"p=<(?P<pos>.*)>, v=<(?P<vel>.*)>, a=<(?P<acc>.*)>")
NUM_TIMESTEPS = 1000


class Point:
    def __init__(self, pos: tuple[int, int, int], vel: tuple[int, int, int], acc: tuple[int, int, int]):
        self.pos = pos
        self.vel = vel
        self.acc = acc

    def __repr__(self) -> str:
        return ", ".join([
            f"p=<{','.join(str(p) for p in self.pos)}>",
            f"v=<{','.join(str(v) for v in self.vel)}>",
            f"a=<{','.join(str(a) for a in self.acc)}>",
        ])

    @classmethod
    def from_line(cls, line: str) -> "Point":
        match = re.match(REGEX_PATTERN, line)
        assert match is not None
        px, py, pz = match.group("pos").strip().split(",")
        vx, vy, vz = match.group("vel").strip().split(",")
        ax, ay, az = match.group("acc").strip().split(",")
        pos = (int(px), int(py), int(pz))
        vel = (int(vx), int(vy), int(vz))
        acc = (int(ax), int(ay), int(az))
        return cls(pos, vel, acc)

    def manhattan_distance(self, loc: tuple[int, int, int] = (0, 0, 0)) -> int:
        return sum(abs(self.pos[i] - loc[i]) for i in range(3))

    def timestep(self) -> "Point":
        new_vel = (self.vel[0] + self.acc[0], self.vel[1] + self.acc[1], self.vel[2] + self.acc[2])
        new_pos = (self.pos[0] + new_vel[0], self.pos[1] + new_vel[1], self.pos[2] + new_vel[2])
        return Point(new_pos, new_vel, self.acc)


def parse_input(puzzle_input: list[str]) -> list[Point]:
    points = []
    for line in puzzle_input:
        points.append(Point.from_line(line))
    return points


def solve_part_1(puzzle_input: list[str]) -> int:
    points = parse_input(puzzle_input)
    for _ in range(NUM_TIMESTEPS):
        points = [p.timestep() for p in points]
    dists = {i: p.manhattan_distance() for i, p in enumerate(points)}
    closest_point, _ = min(dists.items(), key=lambda t: t[1])
    return closest_point


def solve_part_2(puzzle_input: list[str]) -> int:
    points = parse_input(puzzle_input)
    for _ in range(NUM_TIMESTEPS):
        points = [p.timestep() for p in points]

        # remove collisions
        locations = defaultdict(set)
        for i, p in enumerate(points):
            locations[p.pos].add(i)
        indices_to_remove = set()
        for v in locations.values():
            if len(v) > 1:
                indices_to_remove = indices_to_remove.union(v)
        points = [p for i, p in enumerate(points) if i not in indices_to_remove]
    return len(points)
