from itertools import permutations

import numpy as np

from examples import example1_1, example1_2, example1_5, example1_30, example2_6, example2_5, example2_1, example2_196
from helpers import read_file, print_answers

def parse_grid(inp: str):
    rows = inp.split("\n")
    h = len(rows)
    w = len(rows[0])

    grid = np.zeros((w, h), dtype=bool)
    for y, row in enumerate(rows):
        for x, char in enumerate(list(row)):
            if char == "#":
                grid[x][y] = True
    return grid


def solve1(inp: str):
    grid = parse_grid(inp)
    trees = np.argwhere(grid)
    num_squares = 0

    for t in trees:
        x, y = t[0] + 1, t[1] + 1
        w, h = grid.shape
        while x < w and y < h:
            if grid[x][y]:
                c1_x, c1_y = t[0], y
                c2_x, c2_y = x, t[1]

                if grid[c1_x][c1_y] and grid[c2_x][c2_y]:
                    num_squares += 1

            x += 1
            y += 1

    return num_squares

def square_from_diagonal(x1, y1, x2, y2):
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = (x2 - x1) / 2, (y2 - y1) / 2
    return (cx - dy, cy + dx), (cx + dy, cy - dx)

def solve2(inp: str):
    grid = parse_grid(inp)
    trees = np.argwhere(grid)
    w, h = grid.shape
    total_squares = 0
    for d in list(permutations(trees, 2)):
        other_d = square_from_diagonal(d[0][0], d[0][1], d[1][0], d[1][1])
        valid_x = 0 <= other_d[0][0] < w and 0 <= other_d[1][0] < w and other_d[1][0].is_integer() and other_d[0][0].is_integer()
        valid_y = 0 <= other_d[0][1] < h and 0 <= other_d[1][1] < h and other_d[1][1].is_integer() and other_d[0][1].is_integer()

        if not valid_x or not valid_y:
            continue

        other_d_x1 = int(other_d[0][0])
        other_d_y1 = int(other_d[0][1])

        other_d_x2 = int(other_d[1][0])
        other_d_y2 = int(other_d[1][1])


        if grid[other_d_x1][other_d_y1] and grid[other_d_x2][other_d_y2]:
            total_squares += 1

    return int(total_squares / 4)


if __name__ == "__main__":

    assert solve1(example1_1) == 1
    assert solve1(example1_2) == 2
    assert solve1(example1_5) == 5
    assert solve1(example1_30) == 30

    assert solve2(example2_1) == 1
    assert solve2(example2_5) == 5
    assert solve2(example2_6) == 6
    assert solve2(example2_196) == 196

    question_input = read_file("input.txt")
    part1 = solve1(question_input)
    part2 = solve2(question_input)
    print_answers(part1, part2)


