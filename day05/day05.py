from functools import reduce, lru_cache
from itertools import product
import sys

from helpers import read_file, print_answers

@lru_cache
def press(state: int, button: str):

    l = len(button)
    if l == 1:
        state = 10 * state + int(button)

    elif l == 2:
        val = int(button[1])
        if button[0] == "*":
            state = state * val
        else:
            state = state // val
    elif button == "oct":
        state = int(format(state, "o"))
    elif button == "bksp":
        state = state // 10
    elif button[1] == "-" and button[2] == ">":
        state = int(str(state).replace(button[0], button[3]))
    else:
        raise ValueError(f"Unknown button: {button}!")

    return state


def solve1(inp: str):

    inp = inp.replace("[", "").replace("]", "")
    choices = inp.split(" ")

    all_sequences = [
        list(sequence)
        for length in range(3 + 1)
        for sequence in product(choices, repeat=length)
    ]

    answers = set()
    for commands in all_sequences:
        result = reduce(press, commands, 0)
        answers.add(result)

    return sum(answers)


def solve2(inp: str):
    numbers_seen = set()

    inp = inp.replace("[", "").replace("]", "")
    choices = inp.split(" ")

    def do_presses(state):

        for b in choices:
            result = press(state, b)
            if result // 10_000 >= 1 or result == state or result in numbers_seen:
                continue
            else:
                numbers_seen.add(result)
                do_presses(result)

    do_presses(0)
    return sum(numbers_seen)


if __name__ == "__main__":

    sys.setrecursionlimit(10000)

    example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert solve1(example) == 4268
    assert solve2(example) == 35332647

    question_input = read_file("input.txt")
    part1 = solve1(question_input)
    part2 = solve2(question_input)

    print_answers(part1, part2)


