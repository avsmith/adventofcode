#!/usr/bin/env python3

from pathlib import Path

barcodes = Path(__file__).with_name("input.txt").read_text().splitlines()

def valid_size(b):
	for k in range(1, len(b) + 1):
		if all(len(set(b[x::k]) - {"?"}) <= 1
		   for x in range(k)):
		   return k

print("Part 1:", sum(valid_size(b) for b in barcodes))
print("Part 2:", valid_size("".join(barcodes)))