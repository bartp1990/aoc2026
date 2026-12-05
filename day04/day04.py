from collections import Counter
from itertools import chain

from helpers import print_answers, read_file


def calc(inp: str):
    """Based on given characters in the barcode string we know at what positions we need to ensure
    presence of certain characters. If we list the indexes at which each character occurs, we can then
    calculate at what indices af a repeating pattern we would expect them using modular arithmetic.

    Let's say we have a repeating pattern of 3 letters, then we can do i mod 3 for each position-index i
    of the string. That gives us, per letter, at what positions in the pattern the letter should occur
    to be a valid 3 letter pattern.

    By combining these pattern indices for all letters we can check that no two letters
    occupy the same index in the repeating pattern. If it does clash it means the pattern length is
    still too small, and we need to try a pattern of bigger length.

    By trying repeating patterns from smallest to biggest, we will eventually find the pattern
    length that will satisfy all constraints and produce a fitting pattern.
    """
    c = Counter(inp)

    known_letter_positions = {k: [] for k in c if k != "?"}  # prefill with empty lists
    if len(known_letter_positions) in (0, 1):
        return 1

    for i, c in enumerate(inp):
        if c != "?":
            known_letter_positions[c].append(i)

    for i in range(len(known_letter_positions), len(inp)):
        positions_based_on_mod = {}
        for c in known_letter_positions:
            positions_based_on_mod[c] = set([a % i for a in known_letter_positions[c]])

        unique_positions = list(chain.from_iterable(positions_based_on_mod.values()))
        if len(unique_positions) != len(set(unique_positions)):
            continue

        return i

    return len(inp)  # No short solution, so full string needed as instruction


def solve1(inp: str):
    lines = inp.split("\n")
    return sum([calc(line) for line in lines])


def solve2(inp: str):
    """Same, just all on one line. This would overwhelm an algorithm that tries many combinations"""
    single_line = inp.replace("\n", "")
    return calc(single_line)


if __name__ == "__main__":
    assert calc("rgbrgbrgbr") == 3
    assert calc("?rv") == 2
    assert calc("o??v???y") == 5
    assert calc("??bg?v??") == 4
    assert calc("??b?????") == 1
    assert calc("???") == 1

    question_input = read_file("input.txt")
    part1 = solve1(question_input)
    part2 = solve2(question_input)
    print_answers(part1, part2)
