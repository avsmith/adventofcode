#!/usr/bin/env python3

from pathlib import Path
from math import isqrt

test = """Seed: abcde
Password start: 60
Password length: 8"""

file = "input.txt"
values = Path(__file__).with_name(file).read_text().split()
#values = test.split()

seed = values[1]
start = int(values[4])
length = int(values[7])

string = str(seed)
round = 0


while len(string) < start + length:
    extract = string[round : 2 * round + 1]

    string += extract[::-1]
    round += 1

print("Part 1:", string[start - 1 : start - 1 + length])


