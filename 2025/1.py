from current_puzzle import current_puzzle

puzzle = current_puzzle()
input_data = puzzle.input_data
example = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""
# input_data = example
part1_count = part2_count = 0
pos = 50

for line in input_data.splitlines():
    direction = line[0]
    number = int(line[1:])
    sign = -1 if direction == 'L' else 1
    part2_count += number // 100
    number %= 100
    crosses = 0
    new_pos = pos
    for _ in range(number):
        new_pos = (new_pos + 100 + sign) % 100
        if new_pos == 0:
            part2_count += 1

    pos = new_pos
    if pos == 0:
        part1_count += 1

puzzle.answer_a = part1_count
print('Part1:', puzzle.answer_a)

puzzle.answer_b = part2_count
print('Part2:', puzzle.answer_b)

