#!/usr/local/bin/python3
from collections import defaultdict
import heapq

DEBUG = False
INPUT = "input"

# PART 1
N = 3
device_ids = defaultdict(int)
with open(INPUT, "r") as input:
    for line in input.readlines():
        device_ids[int(line)] += 1

min_id_heap = []
max_id_heap = []
for id,count in device_ids.items():
    heapq.heappush(min_id_heap, (count, id))
    heapq.heappush(max_id_heap, (-count, id))

solution = 1
for i in range(N):
    largest = heapq.heappop(max_id_heap)
    solution *= largest[1]

print(f"PART 1 - Solution: {solution}")

# PART 2
solution = 1
for i in range(N):
    largest = heapq.heappop(min_id_heap)
    solution *= largest[1]

print(f"PART 2 - Solution: {solution}")