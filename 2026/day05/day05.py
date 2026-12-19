#!/usr/bin/env python3

from itertools import product
import re

from pathlib import Path

buttons = Path(__file__).with_name("input.txt").read_text().split()
buttons = [b.strip("[]") for b in buttons]

possible_buttons = [
			[buttons[0], *combo]
			for r in range(3)
			for combo in product(buttons, repeat=r)
		]

max_length = 3
possible_buttons = [
			list(combo)
			for r in range(1, max_length + 1)
			for combo in product(buttons, repeat=r)
		]	
	
#print(possible_buttons)

def button_result(buttons):
	v = '0'
	for b in buttons:
		if b.isdigit():
			v += b
		if b.startswith("*"):
			v = str(int(v) * int(b[1:]))
		if b.startswith("/"):
			v = str(int(v) // int(b[1:]))
		if match := re.fullmatch(r"(\d)->(\d)", b):
			v= v.replace(*match.groups())
		if b == "oct":
			v = format(int(v),'o')
		if b == 'bksp':
			v = str(int(v) // 10)
	return (v)


print("Part 1:", sum(set([int(button_result(b)) for b in possible_buttons ])))
	
