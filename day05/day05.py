import sys
from functools import lru_cache, reduce
from itertools import product

from helpers import print_answers, read_file


@lru_cache
def press(state: int, button: str):
    """Based on a button instruction, calculate the new integer state."""

    l_instruction = len(button)
    if l_instruction == 1:
        state = 10 * state + int(button)

    elif l_instruction == 2:
        val = int(button[1])
        state = state * val if button[0] == "*" else state // val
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
    """Get a set of all possible button combinations to try.
    Then execute them as a set of commands, making sure to record any unique digits that are found
    so they can be summed as the result."""

    inp = inp.replace("[", "").replace("]", "")
    choices = inp.split(" ")

    all_sequences = [list(sequence) for length in range(3 + 1) for sequence in product(choices, repeat=length)]

    answers = set()
    for commands in all_sequences:
        result = reduce(press, commands, 0)
        answers.add(result)

    return sum(answers)


def solve2(inp: str):
    """Recursively keep pressing buttons, making sure to record unique numbers.
    Stop if the number of digits in the screen goes over 4, or we have already seen the result,
    or if the button press does not change the state of the screen.
    """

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
