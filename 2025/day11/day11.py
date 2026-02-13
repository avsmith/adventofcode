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

def make_paths(g):
	paths = nx.all_simple_paths(g, "you", "out")
	return(paths)


def part1(g):
	paths = make_paths(g)
	return len(list(paths))

def part2(paths, target1="dac", target2="fft"):
	for p in paths:
		print(list(p))
	
	
def main(debug):
	if (debug):
		text = Path("test11.txt").read_text()
	else:
		text = Path("input11.txt").read_text()
	graph = make_graph(text)
	p1 = part1(graph)
	print("Part1:", p1)


if __name__ == "__main__":
	debug = False
	main(debug)
