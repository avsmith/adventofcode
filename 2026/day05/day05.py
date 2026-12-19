#!/usr/bin/env python3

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
		new_v
		for v in states
		for b in buttons
		if int(new_v := press(v, b)) <= 9999
		}
	results.update(map(int, states))

#print(results)
print("Part 1:", sum(results))

states = {"0"}
seen = {"0"}
results = set()

pushes = 0
while states:
	next_states = {
		new_v
		for v in states
		for b in buttons
		if int(new_v := press(v, b)) <= 9999
	}

	results.update(map(int, next_states))

	states = next_states - seen
	seen.update(states)

	pushes += 1

#	print(f"Pushes: {pushes}, new states: {len(states)}")

#print("Unique values:", len(results))
print("Part 2:", sum(results))
	
