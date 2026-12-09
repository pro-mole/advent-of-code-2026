#!/usr/local/bin/python3
from collections import defaultdict
DEBUG = False
INPUT = "input"

colors = "roygbv"

# PART 1
program = ""
with open(INPUT, "r") as input:
    program = input.readline().strip() # Clear the newlie

distance = 0
cur = "r"
for step in program:
    diff = colors.index(step) - colors.index(cur)
    if diff > 0:
        distance += diff
    else:
        distance += len(colors) + diff
    cur = step

print(f"PART 1 - Solution: {distance}")

# PART 2
step_count = defaultdict(int)
for step in program:
    step_count[step] += 1

# Start from any step; always pick a step with the farthest distance from itself, then continue until the program is exhausted
distance = 0
cur = "r"
steps = len(program)
while steps > 0:
    for offset in range(6, 0, -1):
        next_step = colors[(colors.index(cur) + offset) % len(colors)]
        if step_count[next_step] > 0:
            if DEBUG: print(f"{cur} > {next_step} +{offset}")
            distance += offset
            step_count[next_step] -= 1
            steps -= 1
            cur = next_step
            break

print(f"PART 2 - Solution: {distance}")