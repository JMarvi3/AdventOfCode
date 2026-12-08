from current_puzzle import current_puzzle
from collections import Counter

puzzle = current_puzzle()
input_data = puzzle.input_data

c = Counter(input_data.splitlines())
items = list(map(lambda x: int(x[0]), c.most_common()))

x, y, z = items[:3]

answer_a = x * y * z
if answer_a is not None:
    puzzle.answer_a = answer_a
    print('Part1:', puzzle.answer_a)


x, y, z = items[-3:]

answer_b = x * y * z
if answer_b is not None:
    puzzle.answer_b = answer_b
    print('Part2:', puzzle.answer_b)


l = list(map(lambda x: int(x[0]), Counter(input_data.splitlines())))
from collections import Counter
part1, part2 = (lambda seq: (seq[0]*seq[1]*seq[2], seq[-3]*seq[-2]*seq[-1]))(list(map(lambda x: int(x[0]), Counter(input_data.splitlines()).most_common())))
print(part1, part2)

part1, part2 = (lambda seq: (seq[0][0]*seq[1][0]*seq[2][0], seq[-3][0]*seq[-2][0]*seq[-1][0]))(sorted((lambda items:[(int(items[i]),next((k for k in range(i, len(items)) if items[k] != items[i]), len(items)) - i) for i in range(len(items)) if i == 0 or items[i] != items[i - 1]])(sorted(input_data.splitlines())), key=lambda elem:elem[1], reverse=True))
print(part1, part2)