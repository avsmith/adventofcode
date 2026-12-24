#!/usr/bin/env python3

from pathlib import Path
from itertools import product

test = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

from collections import defaultdict

file = "input.txt"


def load_lights(file):
    lines = Path(__file__).with_name(file).read_text().splitlines()
    lights = defaultdict(set)

    for line in lines:
        light, connections = line.split("-")
        for neighbor in connections.split(","):
            lights[light].add(neighbor)
            lights[neighbor].add(light)
    return lights


lights = load_lights(file)


def remove_edges(lights):
    to_remove = {k for k, v in lights.items() if len(v) < 4}

    return {k: v - to_remove for k, v in lights.items() if k not in to_remove}


def part1(lights):
    while len(lights) > 1:
        lights = remove_edges(lights)

    return next(iter(lights))


print("Part 1:", part1(lights))


def distances(start, lights):
    depth = 0
    states = {start}
    dist = {start: 0}
    while states:
        depth += 1
        next_states = {
            neighbor
            for light in states
            for neighbor in lights[light]
            if neighbor not in dist
        }

        for light in next_states:
            dist[light] = depth

        states = next_states

    return dist


known = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}


def get_xy(d1, d2, width):
    y = (d1 + d2 - width) // 2
    x = d1 - y
    return (x, y)


def transform(x, y, swap, sx, sy, ox=0, oy=0):
    if swap:
        x, y = y, x

    return x * sx + ox, y * sy + oy


def align_grid(coords, known):
    for swap, sx, sy in product([False, True], [1, -1], [1, -1]):
        offsets = []

        for light, (kx, ky) in known.items():
            tx, ty = transform(*coords[light], swap, sx, sy)
            offsets.append((kx - tx, ky - ty))

        if len(set(offsets)) == 1:
            return (swap, sx, sy, *offsets[0])
    raise ValueError("No matching orientation found")


def reconstruct_grid(lights):
    corners = [k for k, v in lights.items() if len(v) == 2]

    first_corner = corners[0]
    dists_corner1 = distances(first_corner, lights)

    second_corner = min(
        (c for c in corners if c != first_corner), key=dists_corner1.get
    )

    dists_corner2 = distances(second_corner, lights)
    width = dists_corner1[second_corner]

    return {
        light: get_xy(dists_corner1[light], dists_corner2[light], width)
        for light in lights
    }


def adjust_coords(lights, known):
    coords = reconstruct_grid(lights)
    alignment = align_grid(coords, known)

    return {light: transform(*pos, *alignment) for light, pos in coords.items()}


def get_adjusted_pos(lights, light):
    coords = adjust_coords(lights, known)
    return coords[light]


def part2(lights, known):
    return adjust_coords(lights, known)["2026"]


print("Part 2:", part2(lights, known))
