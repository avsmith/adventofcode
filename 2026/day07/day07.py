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


# ==================================================
# Part 1
# ==================================================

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


# ==================================================
# Part 2 - Equivalent locations
# ==================================================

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


def rebuild_locations():
    merged = defaultdict(list)

    for name, instructions in locations.items():
        name = canonical(name)

        for location in instructions:

            if location[0] == "at":
                merged[name].append(location)

            elif location[0] == "from":
                _, xo, yo, ref = location

                merged[name].append(
                    ("from", xo, yo, canonical(ref))
                )

            elif location[0] == "between":
                _, ref1, ref2 = location

                merged[name].append(
                    ("between", *sorted([
                        canonical(ref1),
                        canonical(ref2)
                    ]))
                )

    # Remove duplicate instructions
    return {
        name: list(dict.fromkeys(instructions))
        for name, instructions in merged.items()
    }


# ==================================================
# Discover equivalent locations
# ==================================================

def discover_equivalents(merged_locations):
    equivalents = defaultdict(list)

    for name, instructions in merged_locations.items():
        for location in instructions:

            equivalents[location].append(name)

            if location[0] == "from":
                _, xo, yo, ref = location

                # A is +0,+0 from B
                if xo == 0 and yo == 0:
                    merge(name, ref)

            elif location[0] == "between":
                _, ref1, ref2 = location

                # A is between B and B
                if ref1 == ref2:
                    merge(name, ref1)

                # A is between A and B
                elif name == ref1:
                    merge(name, ref2)

                # A is between B and A
                elif name == ref2:
                    merge(name, ref1)

    # Identical instructions imply equivalent locations
    for names in equivalents.values():
        for name in names[1:]:
            merge(names[0], name)

    # Same midpoint and one shared endpoint
    for name, instructions in merged_locations.items():

        midpoints = [
            location[1:]
            for location in instructions
            if location[0] == "between"
        ]

        for (a, b), (c, d) in combinations(midpoints, 2):

            if a == c:
                merge(b, d)

            elif a == d:
                merge(b, c)

            elif b == c:
                merge(a, d)

            elif b == d:
                merge(a, c)


# ==================================================
# Relative offsets
# ==================================================

def get_offsets(merged_locations):
    offsets = {}

    for name, instructions in merged_locations.items():
        for location in instructions:

            if location[0] == "from":
                _, xo, yo, ref = location

                offsets[name, ref] = (xo, yo)
                offsets[ref, name] = (-xo, -yo)

    return offsets


# ==================================================
# Discover offsets between midpoints
# ==================================================

def discover_midpoint_offsets(merged_locations):
    offsets = get_offsets(merged_locations)
    new_instructions = set()

    midpoints = [
        (name, location[1], location[2])
        for name, instructions in merged_locations.items()
        for location in instructions
        if location[0] == "between"
    ]

    for (a, b, c), (d, e, f) in combinations(midpoints, 2):

        # Check both possible endpoint pairings
        for r1, r2 in [(e, f), (f, e)]:

            offset1 = (0, 0) if b == r1 else offsets.get((b, r1))
            offset2 = (0, 0) if c == r2 else offsets.get((c, r2))

            if offset1 is None or offset2 is None:
                continue

            if offset1 == offset2 and a != d:
                xo, yo = offset1

                new_instructions.add(
                    (a, ("from", xo, yo, d))
                )

    return new_instructions


# ==================================================
# Repeatedly simplify instructions
# ==================================================

while True:
    previous_count = len(aliases)
    new_count = 0

    merged_locations = rebuild_locations()

    discover_equivalents(merged_locations)

    # Rebuild after discovering new aliases
    merged_locations = rebuild_locations()

    for name, instruction in discover_midpoint_offsets(merged_locations):

        if instruction not in merged_locations.get(name, []):
            if instruction not in locations[name]:
                locations[name].append(instruction)
                new_count += 1

    if len(aliases) == previous_count and new_count == 0:
        break


merged_locations = rebuild_locations()


# ==================================================
# Populate known absolute positions
# ==================================================

positions = {}

for name, instructions in merged_locations.items():
    for location in instructions:

        if location[0] == "at":
            positions[name] = (location[1], location[2])


# ==================================================
# Constraint propagation
# ==================================================

while canonical("X") not in positions:
    previous_count = len(positions)

    for name, instructions in merged_locations.items():
        for location in instructions:

            if location[0] == "from":
                _, xo, yo, ref = location

                # Calculate name from ref
                if ref in positions and name not in positions:
                    x, y = positions[ref]
                    positions[name] = (x + xo, y + yo)

                # Calculate ref from name
                elif name in positions and ref not in positions:
                    x, y = positions[name]
                    positions[ref] = (x - xo, y - yo)

            elif location[0] == "between":
                _, ref1, ref2 = location

                # Calculate midpoint
                if (
                    name not in positions
                    and ref1 in positions
                    and ref2 in positions
                ):
                    x = (positions[ref1][0] + positions[ref2][0]) // 2
                    y = (positions[ref1][1] + positions[ref2][1]) // 2

                    positions[name] = (x, y)

                # Calculate first endpoint
                elif (
                    ref1 not in positions
                    and name in positions
                    and ref2 in positions
                ):
                    x = 2 * positions[name][0] - positions[ref2][0]
                    y = 2 * positions[name][1] - positions[ref2][1]

                    positions[ref1] = (x, y)

                # Calculate second endpoint
                elif (
                    ref2 not in positions
                    and name in positions
                    and ref1 in positions
                ):
                    x = 2 * positions[name][0] - positions[ref1][0]
                    y = 2 * positions[name][1] - positions[ref1][1]

                    positions[ref2] = (x, y)

    if len(positions) == previous_count:
        break


# ==================================================
# Part 2 result
# ==================================================

print("Part 2:", positions.get(canonical("X")))
