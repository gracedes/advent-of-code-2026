import os
from collections import Counter
import math

def get_example_input():
    s = """57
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
76"""
    return s.splitlines()

def get_input():
    with open('solutions/day1/input.txt') as f:
        return [x.strip() for x in f.readlines()]

def task1():
    numbers = [int(x) for x in get_input()]
    c = Counter(numbers)
    most_common = c.most_common(3)
    return math.prod([x[0] for x in most_common])

def task2():
    numbers = [int(x) for x in get_input()]
    c = Counter(numbers)
    least_common = c.most_common()[:-4:-1]
    return math.prod([x[0] for x in least_common])