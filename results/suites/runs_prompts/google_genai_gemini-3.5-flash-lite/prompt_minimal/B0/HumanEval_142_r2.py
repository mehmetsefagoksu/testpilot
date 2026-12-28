import pytest
from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # Indices:
    # 0: multiple of 3 -> 1**2 = 1
    # 1: neither -> 2
    # 2: neither -> 3
    # Total sum: 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # Indices:
    # 0: multiple of 3 -> (-1)**2 = 1
    # 1: neither -> -5
    # 2: neither -> 2
    # 3: multiple of 3 -> (-1)**2 = 1
    # 4: multiple of 4 and not 3 -> (-5)**3 = -125
    # Total sum: 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_multiple_of_3_and_4():
    # Index 0 is a multiple of both 3 and 4 (0 % 3 == 0 takes precedence in the code)
    # lst = [2, 1, 1, 1, 1]
    # Index 0: 2**2 = 4
    # Index 1: 1
    # Index 2: 1
    # Index 3: 1**2 = 1
    # Index 4: 1**3 = 1
    # Total: 4 + 1 + 1 + 1 + 1 = 8
    assert sum_squares([2, 1, 1, 1, 1]) == 8

def test_multiple_of_4_not_3():
    # Indices:
    # 0: index 0 -> 2**2 = 4 (multiple of 3)
    # 1: index 1 -> 1
    # 2: index 2 -> 1
    # 3: index 3 -> 1**2 = 1 (multiple of 3)
    # 4: index 4 -> 2**3 = 8 (multiple of 4 and not 3)
    # Total: 4 + 1 + 1 + 1 + 8 = 15
    assert sum_squares([2, 1, 1, 1, 2]) == 15
