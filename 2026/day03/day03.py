#!/usr/bin/env python3

test = """#.#.#
.....
#.#.#
.....
#.#.#"""

test2 = """#####
#####
#####
#####
#####"""

#f = open(os.path.join(sys.path[0], "input.txt"))
#data = f.read()

f = open("input.txt", "r", encoding="utf-8")
d = f.read()

grid = [list(line) for line in d.splitlines()]

count = 0
box_sizes = list(range(1,len(grid)))
#print(box_sizes)

for i in range(len(grid)-1):
	for j in range(len(grid)-1):
		for w in box_sizes:
			bot = i+w
			right = j+w
			if bot < len(grid) and right < len(grid):
				if all(x == "#" for x in [grid[i][j],grid[bot][j],grid[i][right],grid[bot][right]]):
					count += 1

print(count)



def all_pivot_squares(r, c, height, width):
			west = c
			east = width - 1 - c
			south = height - 1 - r
			
			max_d = min(south, east + west)
			
			for d in range(1, max_d + 1):
				min_b = max(0, d - east)
				max_b = min(d - 1, west)
			
				for b in range(min_b, max_b + 1):
					a = d - b
			
					yield (
						(r, c),              # TL
						(r + b, c + a),      # TR
						(r + a, c - b),      # BL
						(r + d, c + a - b)   # BR
					)



height = len(grid)
width = len(grid[0])

count2 = 0

for i in range(height):
	for j in range(width):
		if grid[i][j] != "#":
			continue

		for square in all_pivot_squares(i, j, height, width):
			if all(grid[r][c] == "#" for r, c in square):
				count2 += 1

print(count2)		
			