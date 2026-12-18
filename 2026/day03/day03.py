#!/usr/bin/env python3

from pathlib import Path


def count_squares(grid):
	points = {
		(r, c)
		for r, row in enumerate(grid)
		for c, ch in enumerate(row)
		if ch == "#"
	}

	unrotated = 0
	rotated = 0

	for r, c in points:
		for rr, cc in points:
			if cc <= c or rr < r:
				continue

			a = cc - c
			b = rr - r

			if ((r + a, c - b) in points and
				(r + a + b, c + a - b) in points):

				if b == 0:
					unrotated += 1
				else:
					rotated += 1

	return unrotated, rotated


grid = Path(__file__).with_name("input.txt").read_text().splitlines()

unrotated, rotated = count_squares(grid)

print(unrotated)
print(unrotated + rotated)
