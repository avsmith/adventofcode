#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
from itertools import combinations

# ==================================================
# Parse input
# ==================================================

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


from sympy import Symbol, linsolve


def solve_axis(axis):
    symbols = {}
    equations = []

    def var(name):
        if name not in symbols:
            symbols[name] = Symbol(name)
        return symbols[name]

    for name, instructions in locations.items():
        a = var(name)

        for location in instructions:

            if location[0] == "at":
                _, x, y = location
                value = (x, y)[axis]

                equations.append(a - value)

            elif location[0] == "from":
                _, xo, yo, ref = location
                offset = (xo, yo)[axis]

                equations.append(a - var(ref) - offset)

            elif location[0] == "between":
                _, ref1, ref2 = location

                equations.append(2 * a - var(ref1) - var(ref2))
 
    solution = linsolve(equations, list(symbols.values()))
    values = next(iter(solution))

    return dict(zip(symbols, values))


xs = solve_axis(0)
ys = solve_axis(1)


print("Part 1:", (xs["SHOVEL"], ys["SHOVEL"]))
print("Part 2:", (xs["X"], ys["X"]))
