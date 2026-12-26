#!/usr/bin/env python3

from pathlib import Path

file = "input.txt"
lines = Path(__file__).with_name(file).read_text().splitlines()

grid = [list(line) for line in lines]

height = len(grid)
width = len(grid[0])

shapes = {
    "|": {"N", "S"},
    "-": {"E", "W"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}

directions = {
    "N": (-1, 0),
    "S": (1, 0),
    "E": (0, 1),
    "W": (0, -1),
}

opposite = {
    "N": "S",
    "S": "N",
    "E": "W",
    "W": "E",
}

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def print_grid(grid):
    for row in grid:
        print("".join(row))
        

def in_bounds(r, c):
    return 0 <= r < height and 0 <= c < width

def possible_shapes(row, col):
    required = set()
    forbidden = set()
    
    for direction, (dr, dc) in directions.items():
        nr = row + dr
        nc = col + dc
    
        # Check whether neighbour is outside the grid
        if not(in_bounds(nr,nc)):
            forbidden.add(direction)
        
        # Check whether neighbour is an obstruction
        elif grid[nr][nc] == "#":
            forbidden.add(direction)
       # Check whether neighbour is a known trace
        elif grid[nr][nc] in shapes:
            if opposite[direction] not in shapes[grid[nr][nc]]:
                forbidden.add(direction)
            else:
                required.add(direction)
    
        # Update required and forbidden accordingly
    
    return [
        shape
        for shape, connections in shapes.items()
        if required <= connections
        and not forbidden & connections
    ]


for r in range(height):
    for c in range(width):
        if grid[r][c] != ".":
            continue
        possible = possible_shapes(r,c)
        if len(possible) == 1 and grid[r][c] != possible[0]:
            grid[r][c] = possible[0]
            

changed = True
while changed:
    changed = False

    for r in range(height):
        for c in range(width):
    
            if grid[r][c] != ".":
                continue
    
            possible = possible_shapes(r, c)
    
            if len(possible) == 1:
                grid[r][c] = possible[0]
                changed = True
                

def score_grid(grid):
    score = 0
    for r in range(height):
        for c in range(width):
            if grid[r][c] in costs:
                factor = 1 + r + 1000 * c
                score += factor*costs[grid[r][c]]
    return(score)
            
print(score_grid(grid))
    
        