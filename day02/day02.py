from collections import Counter

from helpers import print_answers, read_file

colors = "roygbv"
max_dinstance_rank = "r" + colors[:0:-1]
num_colors = len(colors)
color_rank = dict(zip(colors, range(6), strict=False))


def solve(inp: str):
    """
    Iterate the instruction set once.

    Based on the current position and the
    rank of the current instruction within the repeated set of roygbv, either count up to the
    instruction if it is still to come in the pattern, or wrap around to it if the current
    instruction lies before the current position in terms of rank.
    """
    current_pos = 0
    distance = 0

    for instr in inp:
        instruction_rank = color_rank[instr]
        if instruction_rank > current_pos:
            distance += instruction_rank - current_pos
        else:
            distance += num_colors - current_pos + instruction_rank
        current_pos = instruction_rank

    return distance


def solve_2(inp: str):
    """Resort the string based on max distance rank

    This way, instructions that generate max dinstance will always come first."""

    counter = Counter(inp)
    sorted_instruction = ""
    for char in max_dinstance_rank:
        if char in counter:
            sorted_instruction += char * counter[char]

    return solve(sorted_instruction)


if __name__ == "__main__":
    assert solve("roygbv") == 11
    assert solve("vbgyor") == 30
    assert solve("vvvvvv") == 35

    assert solve_2("vrvbvg") == 33
    assert solve_2("groovyyoyo") == 55
    assert solve_2("roygbvroygbvroygbv") == 103

    question_input = read_file("input.txt")
    part1 = solve(question_input)
    part2 = solve_2(question_input)
    print_answers(part1, part2)
