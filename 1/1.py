import collections
import sys

lines = [int(line.strip()) for line in sys.stdin.read().strip().splitlines()]
counts = collections.Counter(lines)

part_1 = 1
greatest = sorted(counts.values(), reverse=True)[:3]

part_2 = 1
smallest = sorted(counts.values())[:3]

for key, value in counts.items():
    if value in greatest: part_1 *= key
    elif value in smallest: part_2 *= key

print(part_1)
print(part_2)
