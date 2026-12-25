#!/usr/bin/env python3

from pathlib import Path
from math import isqrt

# test = """Seed: abcde
# Password start: 60
# Password length: 8"""

file = "input.txt"
values = Path(__file__).with_name(file).read_text().split()
# values = test.split()

seed = values[1]
start = int(values[4])
length = int(values[7])


def triangular(n):
    return n * (n + 1) // 2


def get_character(index):
    while index >= len(seed):
        k = index - len(seed)
        n = (isqrt(8 * k + 1) - 1) // 2 + 1
        previous_length = len(seed) + triangular(n - 1)
        offset = index - previous_length
        index = 2 * n - 2 - offset

    return seed[index]


addition = 100000000000000

password = ""
for i in range(start + addition - 1, start + addition + length - 1):
    password += get_character(i)


def get_password(start, length):
    password = ""
    for i in range(start - 1, start + length - 1):
        password += get_character(i)
    return password


print("Part 1:", get_password(start, length))
print("Part 2:", get_password(start + addition, length))
