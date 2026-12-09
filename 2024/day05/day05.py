#!/usr/bin/env python

import os
import sys

test = """47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

5,75,47,61,53,29,6
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47,5
"""

rules = {}
updates = []
with open("input05.txt") as f:
    for line in f:
        if "|" in line:
            a, b = line.strip().split("|")
            if a not in rules:
                rules[a] = []
            rules[a].append(b)
        else:
            if line.strip():
                updates.append(line.strip().split(","))


def correct_order(update: list, fix_wrong=False) -> int:
    for i in range(len(update)):
        for j in range(i + 1, len(update)):
            rule = rules.get(update[j], [])
            if update[i] in rule:
                if fix_wrong:
                    update[i], update[j] = update[j], update[i]
                    return correct_order(update, True)
                else:
                    return 0

    return int(update[len(update) // 2])


result_1 = 0
result_2 = 0
for update in updates:
    result_1 += correct_order(update)
    result_2 += correct_order(update, True)

print("Solution 1:", result_1)
print("Solution 2:", result_2 - result_1)