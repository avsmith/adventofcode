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

locations = defaultdict(list)

for line in lines:
    start, instruction = line.split(" is ")
    parts = instruction.split()

    if parts[0] == "at":
        x, y = map(int, parts[1].split(","))
        locations[start].append(("at", x, y))

    elif parts[0] == "between":
        locations[start].append(("between", parts[1], parts[3]))

    elif parts[1] == "from":
        x, y = map(int, parts[0].split(","))
        locations[start].append(("from", x, y, parts[2]))


def resolve_instruction(location):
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
        return c[0] + xo, c[1] + yo

    elif location[0] == "at":
        return location[1], location[2]

    raise ValueError("No matching instruction found")


def get_position(name):
    for instruction in locations.get(name, []):
        try:
            return resolve_instruction(instruction)
        except KeyError:
            continue

    raise KeyError(name)


print("Part 1:", get_position("SHOVEL"))

positions = {}


# ats = [(x,locations[x]) for x in locations if locations[x][0][0] == 'at' ]
#
# for at in ats:
#     name = at[0]
#     if name not in positions:
#         #positions[name] =
#         print(at[1])

for name in locations:
    for location in locations[name]:
        if location[0] == "at" and name not in positions:
            positions[name] = (location[1], location[2])

from collections import defaultdict

equivalents = defaultdict(list)

for name in locations:
    for location in locations[name]:
        if location[0] == "from":
            equivalents[location].append(name)

        elif location[0] == "between":
            _, ref1, ref2 = location
            key = ("between", *sorted([ref1, ref2]))
            equivalents[key].append(name)

equivalents = {key: names for key, names in equivalents.items() if len(set(names)) > 1}

aliases = {}

def canonical(name):
    while name in aliases:
        name = aliases[name]
    return name

def merge(a, b):
    a = canonical(a)
    b = canonical(b)

    if a != b:
        aliases[b] = a

for names in equivalents.values():
        for name in names[1:]:
            merge(names[0], name)

while "X" not in positions:
    previous_count = len(positions)
    for name in locations:
        for location in locations[name]:
            if location[0] == "from":
                _, xo, yo, ref = location

                if ref in positions and name not in positions:
                    x, y = positions[ref]
                    positions[name] = (x + xo, y + yo)

                elif name in positions and ref not in positions:
                    x, y = positions[name]
                    positions[ref] = (x - xo, y - yo)
            elif location[0] == "between":
                _, ref1, ref2 = location
                if name not in positions and ref1 in positions and ref2 in positions:
                    x = (positions[ref1][0] + positions[ref2][0]) // 2
                    y = (positions[ref1][1] + positions[ref2][1]) // 2
                    positions[name] = (x, y)
                elif ref1 not in positions and name in positions and ref2 in positions:
                    x = 2 * positions[name][0] - positions[ref2][0]
                    y = 2 * positions[name][1] - positions[ref2][1]
                    positions[ref1] = (x, y)

                elif ref2 not in positions and name in positions and ref1 in positions:
                    x = 2 * positions[name][0] - positions[ref1][0]
                    y = 2 * positions[name][1] - positions[ref1][1]
                    positions[ref2] = (x, y)

    for names in equivalents.values():
        for name in names:
            if name in positions:
                for other in names:
                    if other not in positions:
                        positions[other] = positions[name]
                break
    print("New positions:", len(positions) - previous_count)
    if len(positions) == previous_count:
        break


for name in ["X", "FKN", "FSWWJM", "VDQQCG"]:
    print(name)
    print("  Position:", positions.get(name))
    print("  Instructions:", locations.get(name))
