#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
from fractions import Fraction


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
# Collect all location names
# ==================================================

names = set(locations)

for instructions in locations.values():
    for location in instructions:
        if location[0] == "from":
            names.add(location[3])

        elif location[0] == "between":
            names.update(location[1:])

names = sorted(names)

columns = {
    name: i
    for i, name in enumerate(names)
}

n = len(names)


# ==================================================
# Build augmented matrix
# ==================================================

matrix = []

for name, instructions in locations.items():
    for location in instructions:

        row = [Fraction(0)] * (n + 2)

        if location[0] == "at":
            _, x, y = location

            row[columns[name]] = Fraction(1)
            row[-2] = Fraction(x)
            row[-1] = Fraction(y)

        elif location[0] == "from":
            _, xo, yo, ref = location

            row[columns[name]] += 1
            row[columns[ref]] -= 1
            row[-2] = Fraction(xo)
            row[-1] = Fraction(yo)

        elif location[0] == "between":
            _, ref1, ref2 = location

            row[columns[name]] += 2
            row[columns[ref1]] -= 1
            row[columns[ref2]] -= 1

        matrix.append(row)


# ==================================================
# Gauss-Jordan elimination
# ==================================================

def gaussian_elimination(matrix, n):
    pivot_row = 0

    for col in range(n):

        # Find a row with a nonzero pivot
        pivot = None

        for r in range(pivot_row, len(matrix)):
            if matrix[r][col] != 0:
                pivot = r
                break

        # No pivot in this column
        if pivot is None:
            continue

        # Swap rows
        matrix[pivot_row], matrix[pivot] = (
            matrix[pivot],
            matrix[pivot_row]
        )

        # Normalize the pivot row
        divisor = matrix[pivot_row][col]

        matrix[pivot_row] = [
            value / divisor
            for value in matrix[pivot_row]
        ]

        # Eliminate this column from every other row
        for r in range(len(matrix)):

            if r == pivot_row:
                continue

            factor = matrix[r][col]

            if factor == 0:
                continue

            matrix[r] = [
                a - factor * b
                for a, b in zip(matrix[r], matrix[pivot_row])
            ]

        pivot_row += 1

        if pivot_row == len(matrix):
            break

    return matrix


matrix = gaussian_elimination(matrix, n)


# ==================================================
# Extract uniquely determined positions
# ==================================================

positions = {}

for row in matrix:

    nonzero = [
        i
        for i in range(n)
        if row[i] != 0
    ]

    # Check for contradictory equations
    if not nonzero:
        if row[-2] != 0 or row[-1] != 0:
            raise ValueError("Inconsistent equations")

    # Exactly one unknown remains
    elif len(nonzero) == 1:
        col = nonzero[0]

        x = row[-2] / row[col]
        y = row[-1] / row[col]

        positions[names[col]] = (x, y)


# ==================================================
# Results
# ==================================================

print("Part 1:", positions.get("SHOVEL"))
print("Part 2:", positions.get("X"))
