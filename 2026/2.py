from current_puzzle import current_puzzle

puzzle = current_puzzle()
input_data = puzzle.input_data

positions = {c: i for i, c in enumerate('roygbv')}
chars = {i: c for i, c in enumerate('roygbv')}
waypoints = 6

def calc_distance(c, sub_pos):
    c_pos = positions[c]
    if c_pos <= sub_pos:
        return waypoints - (sub_pos - c_pos)
    else:
        return c_pos - sub_pos

def part1(data):
    position = 0
    for c in data:
        position += calc_distance(c, position % waypoints)
        # print(f'{c}, {diff} {position}')
    return position

for data, result in [('obbvb', 16), ('roygbv', 11), ('vbgyor', 30), ('vvvvvv', 35)]:
    if part1(data) != result:
        print(f'{data} != {result}')

answer_a = part1(input_data)
if answer_a is not None:
    puzzle.answer_a = answer_a
    print('Part1:', puzzle.answer_a)

from collections import Counter

best_choices = {}
for position in range(waypoints):
        choices = [(c, calc_distance(c, position)) for c in 'roygbv']
        choices.sort(key=lambda elem: elem[1], reverse=True)
        best_choices[position] = choices

def part2(data):
    position = 0
    count = Counter(data)
    while True:
        sub_pos = position % waypoints
        for c, distance in best_choices[sub_pos]:
            if count[c] > 0:
                position += distance
                count[c] -= 1
                if count[c] == 0:
                    count.pop(c)
                break
        if not count: break
    return position

for data, result in [('rybryb', 32), ('vrvbvg', 33), ('groovyyoyo', 55), ('roygbvroygbvroygbv', 103)]:
    answer = part2(data)
    if answer != result:
        print(f'{data} != {result} ({answer})')

# print(part2(input_data))
answer_b = part2(input_data)
if answer_b is not None:
    puzzle.answer_b = answer_b
    print('Part2:', puzzle.answer_b)
