#!/usr/bin/env python

import os
import sys

from collections import defaultdict


test = """....#.....x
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

grid = [[c for c in l] for l in input.splitlines()]


startx = 0
starty = 0

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "^":
            startx = x
            starty = y
            

my = len(grid)
mx = len(grid[0])

startdir = "^"
movex = 0
movey = -1

def turn(d):
    if d == "^":
        return(">",1,0)
    elif d ==">":
        return("~",0,1)
    elif d == "~":
        return("<",-1,0)
    elif d == "<":
        return("^",0,-1)
    

def find_moves(direction="^", x=0, y=0):
    zs = defaultdict(str)
    zs[(x,y)] = "Z"

    while x >= 0 and x < mx and y >=0 and y < my:
        nx = x + movex
        ny = y + movey
    
        if nx <0 or nx >= mx or ny <0 or ny >= my:
            break
        elif grid[ny][nx] == "#":
            direction, movex, movey = turn(direction)
        else:
            x= nx
            y = ny
            zs[(x,y)] = "Z"
    return(len(zs))
    
print(find_moves(startdir, startx, starty))
    

 

