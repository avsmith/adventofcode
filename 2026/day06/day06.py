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

file = "input.txt"

def load_lights(file):
	lines = Path(__file__).with_name(file).read_text().splitlines()
	lights = defaultdict(set)
	
	for line in lines:
		light, connections = line.split("-")
		for neighbor in connections.split(","):
			lights[light].add(neighbor)
			lights[neighbor].add(light)
	return(lights)

lights = load_lights(file)

def remove_edges(lights):
	to_remove = {k for k, v in lights.items() if len(v) < 4}

	return {
		k: v - to_remove
		for k, v in lights.items()
		if k not in to_remove
	}

def part1(lights):
	while len(lights) > 1:
		lights = remove_edges(lights)
	
	return next(iter(lights))

print("Part 1:", part1(lights))

