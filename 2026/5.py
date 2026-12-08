from current_puzzle import current_puzzle
from functools import partial, cache
from itertools import combinations_with_replacement, product

def to_oct(v):
    return int(oct(v)[2:])

def replace(v, a, b):
    return int(str(v).replace(str(a), str(b)))

def append(v, a):
    return v*10 + a

def mul(v, a):
    return v * a

def floordiv(v, a):
    return v // a

puzzle = current_puzzle()
input_data = puzzle.input_data

sample_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def process_buttons(data):
    actions = dict()
    for button in data.split():
        s = button[1:-1]
        if s.startswith('*'):
            actions[button] = partial(mul, a = int(s[1:]))
        elif s.startswith('/'):
            actions[button] = partial(floordiv, a = int(s[1:]))
        elif s == 'oct':
            actions[button] = to_oct
        elif s == 'bksp':
            actions[button] = partial(floordiv, a = 10)
        elif '->' in s: # ->
            actions[button] = partial(replace, a=s[0], b=s[-1])
        else:
            actions[button] = partial(append, a=int(s))
    return actions

def process_presses(presses):
    v = 0
    for press in presses:
        v = button_actions[press](v)
    return int(v)

button_actions = process_buttons(input_data)

reachable = {0}
for i in range(3):
    new_reachable = reachable.copy()
    for num in reachable:
        for button in button_actions:
            new_reachable.add(button_actions[button](num))
    if len(new_reachable) == len(reachable): break
    reachable = new_reachable

answer_a = sum(reachable)
if answer_a is not None:
    puzzle.answer_a = answer_a
    print('Part1:', puzzle.answer_a)


# button_actions = process_buttons(input_data)

reachable = {0}
while True:
    new_reachable = reachable.copy()
    for num in reachable:
        for button in button_actions:
            result = button_actions[button](num)
            if len(str(result)) <= 4:
                new_reachable.add(result)
    if len(new_reachable) == len(reachable): break
    reachable = new_reachable

answer_b = sum(reachable)
if answer_b is not None:
    puzzle.answer_b = answer_b
    print('Part2:', puzzle.answer_b)
