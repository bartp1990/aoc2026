from collections import Counter
from math import prod

from helpers import print_answers, read_file


def solve(inp):
    """Get the product of the N most and least common numbers in the sequence.

    Use Python Counter object to count occurrences of digits, sort them
    and output the most and least common digits as a tuple.
    """
    c = Counter(list(map(int, inp.split("\n"))))
    s = sorted(list(c.items()), key=lambda x: x[1], reverse=True)

    def calc(x):
        return prod(v[0] for v in x)

    return calc(s[:3]), calc(s[-3:])


if __name__ == "__main__":
    example = read_file("example.txt")
    assert solve(example) == (186276, 193050)

    question_input = read_file("input.txt")
    part1, part2 = solve(question_input)
    print_answers(part1, part2)
