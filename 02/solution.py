#!/usr/local/bin/python3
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