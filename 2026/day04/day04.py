#!/usr/bin/env python3

from pathlib import Path

barcodes = Path(__file__).with_name("input.txt").read_text().splitlines()

total = 0

def valid_size(b):
	for k in range(1,len(b)+1):
		if all([len(set(y) - set("?")) <= 1 for y in [b[x::k] for x in range(len(b))]]):
			return k
		else:
			continue
					
for barcode in barcodes:
	total += valid_size(barcode)


print ("Part 1:", total)
print("Part 2:", valid_size("".join(barcodes)))
