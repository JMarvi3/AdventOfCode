from current_puzzle import current_puzzle
import networkx as nx
import aoc_lib
from functools import cache

puzzle = current_puzzle()
input_data = puzzle.input_data

from time import perf_counter

start_time = perf_counter()

def place_on_grid(g, choice = 0):
    pos = dict()
    places = dict()
    corners = sorted(node for node, degree in g.degree() if degree == 2)
    ul = corners[choice%4]
    corners.sort(key = lambda node: (nx.shortest_path_length(g, ul, node), node))
    if choice//2 == 0:
        ul, ur, bl, br = corners
    else:
        ul, bl, ur, br = corners
    left_path = nx.shortest_path(g, ul, bl)
    right_path = nx.shortest_path(g, ur, br)
    height = len(left_path)
    for y in range(height):
        left, right = left_path[y], right_path[y]
        across_path = nx.shortest_path(g, left, right)
        for x, node in enumerate(across_path):
            pos[node] = (x, y)
            places[x, y] = node
    return pos, places


def parse_graph(data):
    g = nx.Graph()
    for line in data.splitlines():
        id, connected = line.split('-')
        for connected_node in connected.split(','):
            g.add_edge(id, connected_node)
    return g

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