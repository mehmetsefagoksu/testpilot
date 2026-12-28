import pytest
from solution import *


def test_example_first():
    assert sum_squares([1, 2, 3]) == 6


def test_example_empty():
    assert sum_squares([]) == 0


def test_example_negative():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_single_element_at_index_zero_squared():
    # index 0 is a multiple of 3 -> squared
    assert sum_squares([3]) == 9
    assert sum_squares([-4]) == 16


def test_index_one_unchanged():
    assert sum_squares([1, 5]) == 6


def test_index_two_unchanged():
    assert sum_squares([1, 5, 7]) == 13


def test_index_three_squared():
    # index 3 is a multiple of 3 -> squared
    assert sum_squares([0, 0, 0, 4]) == 16


def test_index_four_cubed():
    # index 4 is a multiple of 4 and not 3 -> cubed
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_index_four_cubed_negative():
    assert sum_squares([0, 0, 0, 0, -2]) == -8


def test_index_six_squared_not_cubed():
    # index 6 is a multiple of 3 (not just 4) -> squared
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9


def test_index_eight_cubed():
    # index 8 is multiple of 4 and not 3 -> cubed
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 3]) == 27


def test_index_twelve_squared_precedence():
    # index 12 is a multiple of both 3 and 4 -> squared (multiple of 3 takes priority)
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4


def test_zeros():
    assert sum_squares([0, 0, 0, 0]) == 0


def test_mixed_all_branches():
    # indices: 0 -> ^2, 1 -> id, 2 -> id, 3 -> ^2, 4 -> ^3, 5 -> id, 6 -> ^2
    lst = [1, 2, 3, 4, 5, 6, 7]
    # 1 + 2 + 3 + 16 + 125 + 6 + 49 = 202
    assert sum_squares(lst) == 202


def test_mixed_with_negatives():
    lst = [-2, 3, -4, 5, -2, 1]
    # index0: (-2)^2=4; index1: 3; index2: -4; index3: 5^2=25; index4: (-2)^3=-8; index5: 1
    assert sum_squares(lst) == 4 + 3 - 4 + 25 - 8 + 1


def test_long_list_length_fifteen():
    lst = list(range(1, 16))
    expected = 0
    for i, v in enumerate(lst):
        if i % 3 == 0:
            expected += v ** 2
        elif i % 4 == 0:
            expected += v ** 3
        else:
            expected += v
    assert sum_squares(lst) == expected


def test_ones():
    # list of ones, length 5: idx0 ->1, idx1->1, idx2->1, idx3->1, idx4->1
    assert sum_squares([1, 1, 1, 1, 1]) == 5


def test_large_values():
    lst = [10, 0, 0, 10, 10]
    # idx0: 100, idx1:0, idx2:0, idx3:100, idx4:1000
    assert sum_squares(lst) == 1200


def test_index_sixteen_cubed():
    # index 16 is a multiple of 4 and not 3 -> cubed
    lst = [0] * 16 + [2]
    assert sum_squares(lst) == 8


def test_index_fifteen_squared():
    # index 15 is multiple of 3 -> squared
    lst = [0] * 15 + [5]
    assert sum_squares(lst) == 25
