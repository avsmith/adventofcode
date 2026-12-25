#!/usr/bin/env python3

from pathlib import Path
from functools import cache
from collections import defaultdict
import matplotlib.pyplot as plt

test = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

# lines = test.splitlines()


file = "input.txt"
lines = Path(__file__).with_name(file).read_text().splitlines()

locations = dict()
positions = {}

for line in lines:
    start, instruction = line.split(" is ")
    parts = instruction.split()

    if parts[0] == "at":
        x, y = map(int, parts[1].split(","))
        locations[start] = ("at", x, y)

    elif parts[0] == "between":
        locations[start] = ("between", parts[1], parts[3])

    elif parts[1] == "from":
        x, y = map(int, parts[0].split(","))
        locations[start] = ("from", x, y, parts[2])


def get_position(name):
    location = locations[name]
    if location[0] == "between":
        a = get_position(location[1])
        b = get_position(location[2])
        x = (a[0] + b[0]) // 2
        y = (a[1] + b[1]) // 2
        return x, y
    elif location[0] == "from":
        xo = location[1]
        yo = location[2]
        c = get_position(location[3])
        x = c[0] + xo
        y = c[1] + yo
        return x, y
    elif location[0] == "at":
        return location[1], location[2]

    raise ValueError("No matching instruction found")


print("Part 1:", get_position("SHOVEL"))
