#!/usr/bin/env python

import os
import sys
import copy

from collections import defaultdict


test = """....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...
"""

f = open(os.path.join(sys.path[0], "input06.txt"))
input = f.read()

grid = [[c for c in l] for l in test.splitlines()]


startx = 0
starty = 0


for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "^":
            startx = x
            starty = y


my = len(grid)
mx = len(grid[0])


def turn(d):
    if d == "^":
        return (">", 1, 0)
    elif d == ">":
        return ("~", 0, 1)
    elif d == "~":
        return ("<", -1, 0)
    elif d == "<":
        return ("^", 0, -1)


def find_moves(x=0, y=0, g=grid, direction="^", movex=0, movey=-1):
    zs = defaultdict(str)
    zs[(x, y)] = "Z"
    path = defaultdict(int)
    sx = copy.deepcopy(x)
    sy = copy.deepcopy(y)
    sd = copy.deepcopy(direction)
    while x >= 0 and x < mx and y >= 0 and y < my:
        nx = x + movex
        ny = y + movey
        if (x, y, direction) in path.keys() and path[(x, y, direction)] > 1:
            return defaultdict(str)
        elif nx < 0 or nx >= mx or ny < 0 or ny >= my:
            break
        elif g[ny][nx] == "#" or g[ny][nx] == "O":
            direction, movex, movey = turn(direction)
        else:
            x = nx + 0
            y = ny + 0
            zs[(x, y)] = "Z"
            path[(x, y, direction)] += 1
    return zs


# print(list(find_moves(startx,starty).keys()))
# sys.exit("No mas")

print("Part1:", len(find_moves(startx, starty)))


def find_loops(x, y, g):
    path = find_moves(x, y, g)
    del path[(x, y)]
    fixes = defaultdict(str)
    for k in path.keys():
        modx = k[0]
        mody = k[1]
        gc = copy.deepcopy(g)
        gc[mody][modx] = "O"
        print(modx, mody)
        print("\n".join(map("".join, gc)))
        print(len(find_moves(x, y, gc)))


find_loops(startx, starty, grid)


# def find_loops(x, y, grid, direction="^", movex=0, movey=-1):
#    startpath =
