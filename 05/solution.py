#!/usr/local/bin/python3
DEBUG = False
INPUT = "input"

# Performs op onto number (as a string), returning the result
def perform(number, op):
    if op == "bksp":
        return "0" if len(number) <= 1 else number[:-1]
    if op == "oct":
        return f"{int(number):o}"
    if op.isnumeric():
        return op if int(number) == 0 else number + op
    if op[0] == "*":
        return str(int(number) * int(op[1:]))
    if op[0] == "/":
        return str(int(number) // int(op[1:]))
    if "->" in op:
        ops = op.split("->")
        return number.replace(ops[0], ops[1])
    return number

# PART 1
buttons = []
with open(INPUT, "r") as input:
    buttons = [op[1:-1] for op in input.readline().split()]

if DEBUG: print(buttons)
buttons.insert(0, "NOP")

# Generate all 3-button combos and calculate the total sum
results = set()
N = 3
idx = N * [0]
for i in range(len(buttons) ** N):
    number = "0"
    idx[-1] += 1
    for pos in range(N,0,-1):
        if idx[pos-1] < len(buttons):
            break
        else:
            idx[pos-1] = 0
            idx[pos-2] += 1
    for id in idx:
        number = perform(number, buttons[id])
    results.add(int(number))

    if DEBUG:
        op_seq = ";".join([buttons[id] for id in idx])
        print(f"[{op_seq}] => {number}")

print(f"PART 1 - Solution: {sum(results)}")

# PART 2
MAX_SIZE = 4

# Remove the NOP operator, otherwise we'll end up generating ad infinitum
results = set()

# NOTE: recursing in depth gets us a stack overflow; let's do it iteratively in breadth
queue = set()
op_buttons = buttons[1:]
for button in op_buttons:
    queue.add(("0", button))
while len(queue):
    input, op = queue.pop()
    result = perform(input, op)
    if len(result) <= MAX_SIZE and not result in results:
        results.add(result)
        for button in op_buttons:
            queue.add((result, button))

print(f"PART 2 - Solution: {sum([int(R) for R in results])}")