from current_puzzle import current_puzzle
from pprint import pprint
from point import Point2D

puzzle = current_puzzle()
input_data = puzzle.input_data

# input_data = """#.#.#
# .....
# #.#.#
# .....
# #.#.#"""
#
# input_data = """#####
# #####
# #####
# #####
# #####"""

data = input_data.splitlines()

trees = set()
for j, line in enumerate(data):
    for i, c in enumerate(line):
        if c == '#':
            trees.add((j, i))

height, width = len(data), len(data[0])
count = 0
for j, line in enumerate(data):
    for i, c in enumerate(line):
        if (i, j) not in trees: continue
        if i == width-1 or j == height-1: continue
        length = min(height - 1 - j, width - 1 - i)
        for l in range(1, length+1):
            if(i, j + l) in trees and (i + l, j) in trees and (i + l, j + l) in trees:
                # print(f"{i, j}: {l}")
                count += 1

answer_a = count
if answer_a is not None:
    puzzle.answer_a = answer_a
    print('Part1:', puzzle.answer_a)

sample_data = """#######
#######
#######
#######
#######
#######
#######"""

# sample_data = """#..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#"""


# 5
# sample_data = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""

# sample_data = """..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#.."""

# sample_data = """....#..
# .......
# #......
# .......
# ......#
# .......
# ..#...."""

# data = sample_data.splitlines()
# width, height = len(data[0]), len(data)
# trees = set()
# for j, line in enumerate(data):
#     for i, c in enumerate(line):
#         if c == '#':
#             trees.add((j, i))



def calc_other_diag(point1, point2):
    # (x1, y1), (x2, y2) = point1, point2
    mid = (point1 + point2)/2
    delta = (point2 - point1)/2
    point3, point4 = Point2D(mid.x - delta.y, mid.y + delta.x), Point2D(mid.x + delta.y, mid.y - delta.x)
    if point3.is_integer(): point3 = point3.int()
    if point4.is_integer(): point4 = point4.int()
    if point3 < point4:
        return point3, point4
    return point4, point3

# trees = {Point2D(*tree) for tree in trees}
def part2(trees):
    squares = set()
    trees_list = sorted(Point2D(*tree) for tree in trees)
    for i, point1 in enumerate(trees_list):
        for j, point2 in enumerate(trees_list[i+1:]):
            point3, point4 = calc_other_diag(point1, point2)
            if point3 in trees and point4 in trees:
                diag_length = (point2 - point1).length_squared()
                squares.add((min(point1, point2, point3, point4), diag_length))
    return len(squares)


answer_b = part2(trees)
if answer_b is not None:
    puzzle.answer_b = answer_b
    print('Part2:', puzzle.answer_b)
