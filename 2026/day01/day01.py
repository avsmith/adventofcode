#!/usr/bin/env python3

import os
import sys
import numpy as np
from collections import Counter
import math

testdata = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

f = open(os.path.join(sys.path[0], "input.txt"))
data = f.read()

input = [int(x) for x in data.splitlines()]

n = 3
Y = np.array(input)


print("Part 1:", math.prod(list(dict(Counter(Y).most_common(n)).keys())))
print("Part 2:", math.prod(list(dict(Counter(Y).most_common()[:-n-1:-1]).keys())))