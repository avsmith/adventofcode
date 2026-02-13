#!/usr/bin/env python3

from pathlib import Path
import networkx as nx


def make_graph(text):
	g = nx.DiGraph()
	for line in text.splitlines():
		start, ends = line.split(": ")
		for end in ends.split(" "):
			g.add_edge(start,end)
	return(g)

def part1(paths):
	return len(list(paths))
	
def main(debug):
	if (debug):
		text = Path("test11.txt").read_text()
	else:
		text = Path("input11.txt").read_text()
	g = make_graph(text)
	paths = nx.all_simple_paths(g, "you", "out")
	p1 = part1(paths)
	print("Part1:", p1)


if __name__ == "__main__":
	debug = False
	main(debug)
