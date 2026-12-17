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
	