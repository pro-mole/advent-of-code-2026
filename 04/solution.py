#!/usr/local/bin/python3
from collections import defaultdict
DEBUG = False
INPUT = "input"

# PART 1
codes = []
with open(INPUT, "r") as input:
    codes = [line.strip() for line in input.readlines()]

instructions = 0

def min_instruction_length(barcode):
    # Find the smallest n such that each known letter's position mod n is
        # - different to the mod n of other letters
        # - maybe equal to mod n of other letters
        pos = [] # (letter, index) tuples
        distinct = set() # to determine the first value to attempt
        i = -1
        for letter in barcode:
            i += 1
            if letter == "?":
                continue
            distinct.add(letter)
            pos.append((letter, i))
    
        if len(distinct) == 0:
            return 1
        else:
            n = len(distinct)
            while(True):
                valid = True
                mod_val = defaultdict(set)
                for l,i in pos:
                    v = i % n
                    for other,_ in mod_val.items():
                        if other == l:
                            continue
                        elif v in mod_val[other]:
                            valid = False
                            break
                    if valid:
                        mod_val[l].add(v)
                    else:
                        break
                if valid:
                    return n
                n += 1                   

for barcode in codes:
    instructions += min_instruction_length(barcode)

print(f"PART 1 - Solution: {instructions}")

# PART 2
barcode = "".join(codes)
print(f"PART 2 - Solution: {min_instruction_length(barcode)}")
