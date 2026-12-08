from current_puzzle import current_puzzle
from collections import defaultdict, deque
from functools import cache

puzzle = current_puzzle()
input_data = puzzle.input_data

from time import perf_counter

start_time = perf_counter()

@cache
def shortest_path_length(source, target):
    if source > target: return shortest_path_length(target, source)
    queue = deque([(source, 0)])
    visited = set()
    while queue:
        current, length = queue.popleft()
        if current in visited: continue
        visited.add(current)
        if current == target: return length
        for neighbor in g[current]:
            queue.append((neighbor, length + 1))
    raise ValueError("No path to target")

@cache
def shortest_path(source, target):
    if source > target:
        return shortest_path(target, source)[::-1]
    queue = deque([(source, [source])])
    visited = set()
    while queue:
        current, path = queue.popleft()
        if current in visited: continue
        if current == target: return path
        visited.add(current)
        for neighbor in g[current]:
            queue.append((neighbor, path + [neighbor]))
    raise ValueError("No path to target")


def parse_graph(data):
    g = defaultdict(set)
    for line in data.splitlines():
        id, connected = line.split('-')
        neighbors = set(connected.split(','))
        g[id] |= neighbors
        for neighbor in neighbors:
            g[neighbor].add(id)
    return g


def place_on_grid(g, choice = 0):
    pos = dict()
    places = dict()
    corners = sorted(node for node, neighbors in g.items() if len(neighbors) == 2)
    ul = corners[choice%4]
    corners.sort(key = lambda node: (shortest_path_length(ul, node), node))
    if choice//2 == 0:
        ul, ur, bl, br = corners
    else:
        ul, bl, ur, br = corners
    left_path = shortest_path(ul, bl)
    right_path = shortest_path(ur, br)
    height = len(left_path)
    for y in range(height):
        left, right = left_path[y], right_path[y]
        across_path = shortest_path(left, right)
        for x, node in enumerate(across_path):
            pos[node] = (x, y)
            places[x, y] = node
    return pos, places


g = parse_graph(input_data)
_, places = place_on_grid(g)

answer_a = places[20, 20]
if answer_a is not None:
    puzzle.answer_a = answer_a
    print('Part1:', puzzle.answer_a)

sample_data = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

anchors = [(47, 30), (29,59), (56,35)]
# anchors = {'1': (47, 30), '2': (29,59), '3': (56,35)}
anchor_nodes = ['1', '2', '3']

for choice in range(8):
    pos, _ = place_on_grid(g, choice)
    anchor_pos = [pos[node] for node in anchor_nodes]
    dx, dy = anchors[0][0] - anchor_pos[0][0], anchors[0][1] - anchor_pos[0][1]
    new_anchor_pos = [(x + dx, y + dy) for x, y in anchor_pos]
    if new_anchor_pos == anchors:
        answer = f"{pos['2026'][0] + dx},{pos['2026'][1] + dy}"
        break
else:
    raise ValueError('Invalid choice')

answer_b = answer
if answer_b is not None:
    puzzle.answer_b = answer_b
    print('Part2:', puzzle.answer_b)

print(f"elapsed: {perf_counter() - start_time}s")