#!/usr/bin/env python3

from pathlib import Path

test = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''

from collections import defaultdict

lines = Path(__file__).with_name("input.txt").read_text().splitlines()

lights = defaultdict(set)

for line in lines:
	l, c = line.split("-")

	for c2 in c.split(","):
		lights[l].add(c2)
		lights[c2].add(l)
		

print(len(lights))
print(len([k for k, v in lights.items() if len(v) == 1]))

print(len([k for k, v in lights.items() if len(v) == 2]))

print(len([k for k, v in lights.items() if len(v) == 3]))
print(len([k for k, v in lights.items() if len(v) == 4]))


def remove_edges(l):
	to_remove = [k for k, v in l.items() if len(v) <= 3]
	newlights = {k: [x for x in v if x not in to_remove] for k, v in l.items() if len(v) == 4}
	print(len(newlights))
	return(newlights)


while len(lights) > 1:
	lights = remove_edges(lights)
	
print(lights)