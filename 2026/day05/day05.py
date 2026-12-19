#!/usr/bin/env python3

from itertools import product
import re

from pathlib import Path

buttons = Path(__file__).with_name("input.txt").read_text().split()
buttons = [b.strip("[]") for b in buttons]

def press(v, b):
	if b.isdecimal():
		return v + b
	if b.startswith("*"):
		return str(int(v) * int(b[1:]))
	if b.startswith("/"):
		return str(int(v) // int(b[1:]))
	if match := re.fullmatch(r"(\d)->(\d)", b):
		return v.replace(*match.groups())
	if b == "oct":
		return format(int(v), "o")
	if b == "bksp":
		return str(int(v) // 10)

	raise ValueError(f"Unknown button: {b}")
	
states = {"0"}
results = set()

MAX_LENGTH = 3
for _ in range(MAX_LENGTH):
	states = {
		press(v, b)
		for v in states
		for b in buttons
		}
	
	results.update(map(int, states))

#print(results)
print("Part 1:", sum(results))
	
