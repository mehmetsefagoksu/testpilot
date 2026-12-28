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
    # Total sum = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # Indices:
    # 0: index 0 (mult of 3) -> (-1)**2 = 1
    # 1: index 1 (neither) -> -5
    # 2: index 2 (neither) -> 2
    # 3: index 3 (mult of 3) -> (-1)**2 = 1
    # 4: index 4 (mult of 4, not 3) -> (-5)**3 = -125
    # Total sum = 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_multiple_of_3_and_4_priority():
    # Index 12 is a multiple of both 3 and 4.
    # The code checks `if i % 3 == 0:` first, so it should square the entry.
    # Let's create a list with 13 elements, where element at index 12 is 3.
    # index 0: 3**2 = 9
    # indices 1-11: unchanged
    # index 12: multiple of 3 (12 % 3 == 0) -> 2**2 = 4
    lst = [3] + [0] * 11 + [2]
    # sum = 3^2 + 0 + ... + 2^2 = 9 + 4 = 13
    assert sum_squares(lst) == 13

def test_multiple_of_4_not_3():
    # Index 4 is a multiple of 4 and not 3.
    # lst length 5: indices 0, 1, 2, 3, 4
    # index 0: 2 -> 2**2 = 4
    # index 1: 1 -> 1
    # index 2: 1 -> 1
    # index 3: 1 -> 1**2 = 1
    # index 4: 2 -> 2**3 = 8
    # sum = 4 + 1 + 1 + 1 + 8 = 15
    assert sum_squares([2, 1, 1, 1, 2]) == 15
