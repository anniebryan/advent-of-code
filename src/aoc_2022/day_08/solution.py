"""
Advent of Code 2022
Day 8: Treetop Tree House
"""


class Forest:
    def __init__(self, height: int, width: int, trees: dict[int, dict[int, int]]) -> None:
        self.height = height
        self.width = width
        self.trees = trees

    @classmethod
    def from_puzzle_input(cls, puzzle_input: list[str]) -> "Forest":
        height = len(puzzle_input)
        width = len(puzzle_input[0])
        trees: dict[int, dict[int, int]] = {}
        for i in range(height):
            trees[i] = {}
            for j in range(width):
                trees[i][j] = int(puzzle_input[i][j])
        return Forest(height, width, trees)

    def trees_to_edge(self, i: int, j: int) -> tuple[list[int], list[int], list[int], list[int]]:
        top = [self.trees[x][j] for x in range(i)][::-1]
        bottom = [self.trees[x][j] for x in range(i + 1, self.height)]
        left = [self.trees[i][y] for y in range(j)][::-1]
        right = [self.trees[i][y] for y in range(j + 1, self.width)]
        return (top, bottom, left, right)

    def is_visible(self, i: int, j: int) -> bool:
        tree_height = self.trees[i][j]
        for dir in self.trees_to_edge(i, j):
            if len(dir) == 0 or tree_height > max(dir):
                return True
        return False

    def scenic_score(self, i: int, j: int) -> int:
        score = 1
        for dir in self.trees_to_edge(i, j):
            num_visible = 0
            for tree in dir:
                num_visible += 1
                if tree >= self.trees[i][j]:
                    break
            score *= num_visible
        return score


def parse_input(puzzle_input: list[str]) -> Forest:
    return Forest.from_puzzle_input(puzzle_input)


def solve_part_1(puzzle_input: list[str]) -> int:
    forest = parse_input(puzzle_input)
    visible_trees = []
    for i in range(forest.height):
        for j in range(forest.width):
            if forest.is_visible(i, j):
                visible_trees.append((i, j))
    return len(visible_trees)


def solve_part_2(puzzle_input: list[str]) -> int:
    forest = parse_input(puzzle_input)
    scenic_scores = []
    for i in range(forest.height):
        for j in range(forest.width):
            scenic_scores.append(forest.scenic_score(i, j))
    return max(scenic_scores)
