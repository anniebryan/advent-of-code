"""
Advent of Code 2016
Day 7: Internet Protocol Version 7
"""


def _contains_abba(s: str) -> bool:
    for i in range(len(s) - 3):
        if s[i] == s[i + 3] and s[i + 1] == s[i + 2] and s[i] != s[i + 1]:
            return True
    return False


def _supports_tls(s: str) -> bool:
    parts = s.replace("[", "]").split("]")
    outside_brackets = parts[::2]
    inside_brackets = parts[1::2]
    return any(_contains_abba(s) for s in outside_brackets) and not any(_contains_abba(s) for s in inside_brackets)


def _get_aba(s: str) -> set[str]:
    aba_set = set()
    for i in range(len(s) - 2):
        if s[i] == s[i + 2] and s[i] != s[i + 1]:
            aba_set.add(s[i:i + 3])
    return aba_set


def _supports_ssl(s: str) -> bool:
    parts = s.replace("[", "]").split("]")
    outside_brackets = parts[::2]
    inside_brackets = parts[1::2]

    aba_set = set().union(aba for part in outside_brackets for aba in _get_aba(part))
    bab_set = set().union(bab for part in inside_brackets for bab in _get_aba(part))

    for aba in aba_set:
        a, b = aba[0], aba[1]
        if f"{b}{a}{b}" in bab_set:
            return True

    return False


def solve_part_1(puzzle_input: list[str]) -> int:
    num_supports_tls = 0
    for ip in puzzle_input:
        if _supports_tls(ip):
            num_supports_tls += 1
    return num_supports_tls


def solve_part_2(puzzle_input: list[str]) -> int:
    num_supports_ssl = 0
    for ip in puzzle_input:
        if _supports_ssl(ip):
            num_supports_ssl += 1
    return num_supports_ssl
