import string
from typing import List, Callable, Tuple
from functools import cache

import parse

int_pat = parse.compile('{:d}')


def findall(pat, s): return [res.fixed[0] for res in parse.findall(pat, s)]


def findall_ints(s): return findall(int_pat, s)


def add_pts(p1, p2): return tuple(map(sum, zip(p1, p2)))


def bubble_sort(l: List, compare: Callable):
    while True:
        done = True
        for i in range(1, len(l)):
            if compare(l[i - 1], l[i]) > 0:
                l[i - 1], l[i] = l[i], l[i - 1]
                done = False
        if done:
            return

def merge_ranges(ranges: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    ranges = sorted(ranges)
    current_range = ranges[0]
    merged_ranges = []
    for i in range(1, len(ranges)):
        next_range = ranges[i]
        if next_range[0] <= current_range[1]:
            current_range = min(current_range[0], next_range[0]), max(current_range[1], next_range[1])
        else:
            merged_ranges.append(current_range)
            current_range = next_range
    merged_ranges.append(current_range)
    return merged_ranges

add_pts3 = add_pts

dirs = [(0, 1), (-1, 0), (0, -1), (1, 0)]
lower_alpha = string.ascii_lowercase
upper_alpha = string.ascii_uppercase
alpha = string.ascii_letters
num = string.digits
alnum = alpha + num

@cache
def orient(p: tuple[int, int], q: tuple[int, int], r: tuple[int, int]) -> float:
    return (q[0] - p[0])*(r[1] - p[y]) - (q[1] - p[1])*(r[0] - p[0])

def lines_intersect(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int], d: tuple[int, int]):
    o1 = orient(a, b, c)
    o2 = orient(a, b, d)
    o3 = orient(c, d, a)
    o4 = orient(c, d, b)
    if all(o == 0 for o in [o1, o2, o3, o4]):
        return False  # It's okay for lines to touch
    return o1*o2 < 0 and o3*o4 < 0

def box_inside_polygon(points: list[tuple[int, int]], p1: tuple[int, int], p2: tuple[int, int]) -> bool:
    x1, y1, x2, y2 = *p1, *p2
    a, b, c, d = (x1, y1), (x2, y1), (x2, y2), (x1, y2)
    sides = ((a, b), (b, c), (c, d), (d, a))
    for i in range(len(points)):
        p3, p4 = points[i], points[(i+1) % len(points)]
        if lines_intersect(p3, p4, a, b):
            return False
    return True

