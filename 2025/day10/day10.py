#!/usr/bin/env python3

from pathlib import Path
import re
from itertools import combinations


class Switches:
    def __init__(self, s: str):
        self.raw = s

        # --- output mask from [...] ---
        output_txt = re.search(r"\[([^\]]*)\]", s).group(1)
        output_bits = [i for i, c in enumerate(output_txt) if c == "#"]
        self.output = create_number_from_bit_positions(output_bits)

        # --- switches from (...) (...) ---
        switch_txt = re.findall(r"\(([^)]*)\)", s)
        switch_bits = [[int(x) for x in p.split(",") if x] for p in switch_txt]
        self.switches = [create_number_from_bit_positions(bits) for bits in switch_bits]

        # --- scores from {...} (kept as string for now) ---
        m = re.search(r"\{([^}]*)\}", s)
        scores_txt = m.group(1) if m else ""
        self.scores = [int(c) for c in scores_txt.split(",")]

    def find_combos(self, lst):
        # all non-empty subsets, ordered by increasing size
        for r in range( len(lst) + 1):
            for combo in combinations(lst, r):
                yield combo  
    def switch_result(self, numbers) -> int:
        result = 0
        for num in numbers:
            result ^= num
        return result

    def find_match(self):
        """
        Returns the size of the first combo (smallest, because we generate by size)
        whose XOR equals output. Returns None if no match.
        """
        for combo in self.find_combos(self.switches):
            if self.switch_result(combo) == self.output:
                return len(combo)
        return None
    



def create_number_from_bit_positions(positions):
    number = 0
    for position in positions:
        number |= 1 << position
    return number


def part1(text):
    sizes = []
    for line in text.splitlines():
        s = Switches(line)
        sizes.append(s.find_match())
    print(sum(sizes))


# 		s.find_smallest()


def main():
    text = Path("input10.txt").read_text()
    part1(text)


if __name__ == "__main__":
    debug = False
    main()
