import pytest
from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # indices:
    # 0: 0 % 3 == 0 -> 1**2 = 1
    # 1: not multiple of 3 or 4 -> 2
    # 2: not multiple of 3 or 4 -> 3
    # sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # indices:
    # 0: 0 % 3 == 0 -> (-1)**2 = 1
    # 1: none -> -5
    # 2: none -> 2
    # 3: 3 % 3 == 0 -> (-1)**2 = 1
    # 4: 4 % 4 == 0 and 4 % 3 != 0 -> (-5)**3 = -125
    # sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126
