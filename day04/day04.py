from collections import Counter
from itertools import chain

from helpers import read_file, print_answers

def calc(inp: str):
    c = Counter(inp)

    known_letter_positions = {k: [] for k in c.keys() if k != "?"} # prefill with empty lists
    if len(known_letter_positions) in (0,1):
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

    return len(inp) # No short solution, so full string needed as instruction


def solve1(inp:str):
    lines = inp.split("\n")
    return sum([calc(line) for line in lines])

def solve2(inp:str):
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


