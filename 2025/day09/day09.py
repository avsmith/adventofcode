#!/usr/bin/env python3

from pathlib import Path

def find_positions(text):
	positions = []
	
	for y, row in enumerate(text.splitlines()):
		for x, ch in enumerate(row):
			if ch == "#":
				positions.append((x, y))
	
	return(positions)


def find_sizes(positions):
	sizes = []
	for i in range(len(positions)):
		for j in range(i+1, len(positions)):
			x1, y1 = positions[i]
			x2, y2 = positions[j]
			size = (abs(x2-x1)+1)*(abs(y2-y1)+1)
			sizes.append((size,i,j))
	sizes.sort()
	return(sizes)


def part1_test(text):
	positions = find_positions(text)
	sizes = find_sizes(positions)
	return sizes[-1][0]

def part1(text):
	positions = []
	for line in text.splitlines():
		x,y = line.split(",")
		positions.append([int(x),int(y)])
	sizes= find_sizes(positions)
	return sizes[-1][0]


def main():
	text = Path("input09.txt").read_text()
	print(part1(text))



if __name__ == "__main__":
	debug = False
	main()