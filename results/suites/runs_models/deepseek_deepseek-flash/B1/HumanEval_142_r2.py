from solution import *


def test_docstring_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_empty_list():
    assert sum_squares([]) == 0


def test_single_element_index_zero_squared():
    assert sum_squares([3]) == 9
    assert sum_squares([-3]) == 9
    assert sum_squares([0]) == 0


def test_index_multiple_of_three_squared():
    # index 0 -> 4^2=16, index 1 -> 2, index 2 -> 3
    assert sum_squares([4, 2, 3]) == 21
    # index 3 -> 5^2=25, index 0 -> 1, index 1 -> 2, index 2 -> 3
    assert sum_squares([1, 2, 3, 5]) == 31


def test_index_four_cubed():
    # idx0 (mult of 3): 1^2=1, idx1: 2, idx2: 3, idx3 (mult of 3): 4^2=16, idx4: 5^3=125
    assert sum_squares([1, 2, 3, 4, 5]) == 1 + 2 + 3 + 16 + 125


def test_index_twelve_is_multiple_of_both_three_and_four():
    lst = [0] * 13
    lst[12] = 6
    # index 12 is multiple of 3 -> squared
    assert sum_squares(lst) == 36


def test_index_eight_cubed():
    lst = [0] * 9
    lst[8] = 3
    # index 8 is multiple of 4, not of 3 -> cubed
    assert sum_squares(lst) == 27


def test_negative_values_index_four_cubed():
    lst = [0] * 5
    lst[4] = -2
    # index 4 -> (-2)^3 = -8
    assert sum_squares(lst) == -8


def test_negative_values_index_three_squared():
    lst = [0] * 4
    lst[3] = -4
    assert sum_squares(lst) == 16


def test_zeros():
    assert sum_squares([0, 0, 0, 0, 0, 0]) == 0
    assert sum_squares([0] * 12) == 0


def test_unchanged_indices_pass_through():
    # indexes 1,2,5,7 are not multiples of 3 or 4
    lst = [0, 2, 3, 0, 0, 4, 0, 5]
    assert sum_squares(lst) == 2 + 3 + 4 + 5


def test_full_sequence_values():
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    # idx0:1^2=1, idx1:2, idx2:3, idx3:4^2=16, idx4:5^3=125, idx5:6, idx6:7^2=49,
    # idx7:8, idx8:9^3=729, idx9:10^2=100, idx10:11, idx11:12, idx12:13^2=169
    expected = 1 + 2 + 3 + 16 + 125 + 6 + 49 + 8 + 729 + 100 + 11 + 12 + 169
    assert sum_squares(lst) == expected


def test_returns_int():
    assert isinstance(sum_squares([1, 2, 3]), int)
    assert isinstance(sum_squares([]), int)


def test_input_not_mutated():
    lst = [1, 2, 3, 4, 5]
    original = list(lst)
    sum_squares(lst)
    assert lst == original
