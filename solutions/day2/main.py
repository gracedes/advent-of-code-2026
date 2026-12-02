import os
from collections import deque, Counter
from copy import deepcopy

def get_example_input():
    s = """roygbvroygbvroygbv"""
    return s.strip()

PATTERN = deque(['r','o','y','g','b','v'])

def get_input():
    with open('solutions/day2/input.txt') as f:
        return [x.strip() for x in f.read()]

def task1():
    _pattern = deepcopy(PATTERN)
    total = 0
    for c in get_input():
        amount = _pattern.index(c)
        amount = amount if not amount == 0 else len(_pattern)
        total += amount 
        _pattern.rotate(-amount)
    return total

def task2():
    c = Counter(get_input())
    efficient_next = deepcopy(PATTERN)
    efficient_next.rotate(-1)
    efficient_next.reverse()
    total = 0
    previous_key = None
    for efficient_key in efficient_next:
        amount_of_key = c[efficient_key]
        if amount_of_key > 0:
            if previous_key is None:
                total += 6
            else:
                local_pattern = deepcopy(PATTERN)
                idx = local_pattern.index(previous_key)
                local_pattern.rotate(-idx)
                difference = local_pattern.index(efficient_key)
                total += difference
            if amount_of_key > 1:
                total += (amount_of_key - 1) * 6
            previous_key = efficient_key
    return total