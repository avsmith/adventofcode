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
		if bool(re.fullmatch(r"^[0-9]+$", b)):
			v = v + b
		elif match := re.fullmatch(r"\*(\d+)", b) :
			d = int(match.group(1))
			v = str(int(v) * d)
		elif match := re.fullmatch(r"/(\d+)", b) :
			d = int(match.group(1))
			v = str(int(v) // d)
		elif match := re.fullmatch(r"(\d)->(\d)", b):
			f = match.group(1) 
			s = match.group(2) 
			v = v.replace(f,s)
		elif b == "oct":
			v = format(int(v),'o')
		elif b == 'bksp':
			v = str(int(v) // 10)
	return (v)


print("Part 1:", sum(set([int(button_result(b)) for b in possible_buttons ])))
	
