#!/usr/bin/env python3

from collections import Counter
import sys

line = sys.stdin.read().strip()
order = 'roygbv'
waypoints = {c: i for i, c in enumerate(order)}

def dist(line: str):
    cur = 0
    res = 0
    for ch in line:
        target = waypoints[ch]
        res += (target-cur-1)%6 + 1
        cur = target
    return res

# Part 1
print(dist(line))

# Part 2
counts = Counter(line)
optimal_order = 'rvbgyo'
new_line = ''.join(cur*counts[cur] for cur in optimal_order)
print(dist(new_line))
