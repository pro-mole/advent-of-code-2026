#!/usr/local/bin/python3
DEBUG = False
INPUT = "input"

# PART 1
points = set()
HEIGHT = 0
WIDTH = 0
with open(INPUT, "r") as input:
    y = 0
    for line in input:
        x = 0
        for char in line:
            if char == "#":
                points.add((x,y))
            x += 1
        WIDTH = max(WIDTH, x) # not efficient
        y += 1
    HEIGHT = y

squares = 0

# For each point in the panel, look to the right;
# if we find another point, look for the corresponding lower edge (a square has all sides equal)
for y in range(HEIGHT):
    for x in range(WIDTH):
        if (x,y) in points:
            for x2 in range(x+1,WIDTH):
                if (x2, y) in points:
                    y2 = y + (x2-x)
                    if y < HEIGHT:
                        if (x,y2) in points and (x2,y2) in points:
                            squares += 1
                            if DEBUG: print(f"SQUARE: [{x},{y}:{x2},{y2}]")

print(f"PART 1 - Solution: {squares}")

# PART 2
squares = 0
# For each point in the panel, look to the right and below;
# if we find another point, look for the corresponding opposite edge (use the same vector, only rotated)
for y in range(HEIGHT):
    for x in range(WIDTH):
        if (x,y) in points:
            for xoff in range(1, WIDTH-x):
                for yoff in range(0, HEIGHT-y):
                    if (x+xoff, y+yoff) in points:
                        x2 = x - yoff
                        y2 = y + xoff
                        if (y2 + yoff) < HEIGHT and x2 >= 0:
                            if (x2, y2) in points and (x2+xoff, y2+yoff) in points:
                                squares += 1
                                if DEBUG: print(f"SQUARE: [{x},{y};{x+xoff},{y+yoff};{x2},{y2};{x2+xoff},{y2+yoff}]")

print(f"PART 2 - Solution: {squares}")