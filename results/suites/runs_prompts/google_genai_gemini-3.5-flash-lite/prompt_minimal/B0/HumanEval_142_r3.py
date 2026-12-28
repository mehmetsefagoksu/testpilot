import pytest
from solution import sum_squares

def test_empty_list():
    assert sum_squares([]) == 0

def test_example_1():
    # lst = [1, 2, 3]
    # Indices:
    # 0: multiple of 3 -> 1^2 = 1
    # 1: neither -> 2
    # 2: neither -> 3
    # Total sum: 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6

def test_example_2():
    # lst = [-1, -5, 2, -1, -5]
    # Indices:
    # 0: multiple of 3 -> (-1)^2 = 1
    # 1: neither -> -5
    # 2: neither -> 2
    # 3: multiple of 3 -> (-1)^2 = 1
    # 4: multiple of 4 and not 3 -> (-5)^3 = -125
    # Total sum: 1 + (-5) + 2 + 1 + (-125) = -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_multiple_of_three():
    # Index 0: 4^2 = 16
    # Index 1: 5 (unchanged)
    # Index 2: 6 (unchanged)
    # Index 3: 2^2 = 4
    assert sum_squares([4, 5, 6, 2]) == 16 + 5 + 6 + 4

def test_index_multiple_of_four_not_three():
    # Index 0: 2^2 = 4 (multiple of 3 takes precedence)
    # Index 1: 1
    # Index 2: 1
    # Index 3: 1
    # Index 4: 2^3 = 8 (multiple of 4, not 3)
    assert sum_squares([2, 1, 1, 1, 2]) == 4 + 1 + 1 + 1 + 8

def test_index_conflict_three_and_four():
    # Index 12 is a multiple of both 3 and 4.
    # The condition `i % 3 == 0` comes first, so it should square.
    # Let's test a list long enough to reach index 12.
    lst = [1] * 13
    # At index 12 (13th element), i % 3 == 0 is True, so 1^2 = 1.
    # If it cubed, it would still be 1, but we can verify the logic.
    lst[12] = 3
    # Index 12: 3^2 = 9
    # All other indices 0-11:
    # Indices 0, 3, 6, 9 are multiples of 3 -> squared.
    # Indices 4, 8 are multiples of 4 and not 3 -> cubed.
    # Others are unchanged.
    res = sum_squares(lst)
    # Let's manually compute for [1]*13 with lst[12]=3:
    # 0: 1^2 = 1
    # 1: 1
    # 2: 1
    # 3: 1^2 = 1
    # 4: 1^3 = 1
    # 5: 1
    # 6: 1^2 = 1
    # 7: 1
    # 8: 1^3 = 1
    # 9: 1^2 = 1
    # 10: 1
    # 11: 1
    # 12: 3^2 = 9
    expected = 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 9
    assert res == expected
