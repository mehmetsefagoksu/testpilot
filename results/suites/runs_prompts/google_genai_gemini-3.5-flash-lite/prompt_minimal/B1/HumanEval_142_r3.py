import pytest
from solution import sum_squares

def test_example_1():
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    assert sum_squares([]) == 0

def test_example_3():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_multiple_indices():
    # Index 0: 2^2 = 4 (multiple of 3)
    # Index 1: 3 (unchanged)
    # Index 2: 4 (unchanged)
    # Index 3: 5^2 = 25 (multiple of 3)
    # Index 4: 2^3 = 8 (multiple of 4 and not 3)
    # Total: 4 + 3 + 4 + 25 + 8 = 44
    assert sum_squares([2, 3, 4, 5, 2]) == 44
