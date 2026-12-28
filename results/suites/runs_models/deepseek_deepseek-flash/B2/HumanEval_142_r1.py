from solution import *


def test_docstring_example_one():
    assert sum_squares([1, 2, 3]) == 6


def test_docstring_example_empty():
    assert sum_squares([]) == 0


def test_docstring_example_negative():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_single_element_index_zero():
    assert sum_squares([5]) == 25


def test_single_element_negative_zero_index():
    assert sum_squares([-5]) == 25


def test_single_zero():
    assert sum_squares([0]) == 0


def test_index1_unchanged():
    # index 1 -> untouched
    assert sum_squares([0, 7]) == 7


def test_index2_unchanged():
    assert sum_squares([0, 0, 9]) == 9


def test_index3_squared():
    # index 3 is a multiple of 3 -> squared
    assert sum_squares([0, 0, 0, 4]) == 16


def test_index4_cubed():
    # index 4 is a multiple of 4 and not of 3 -> cubed
    assert sum_squares([0, 0, 0, 0, 3]) == 27


def test_index5_unchanged():
    assert sum_squares([0, 0, 0, 0, 0, 6]) == 6


def test_index6_squared():
    assert sum_squares([0, 0, 0, 0, 0, 0, 2]) == 4


def test_index7_unchanged():
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 11]) == 11


def test_index8_cubed():
    assert sum_squares([0] * 8 + [2]) == 8


def test_index12_squared_not_cubed():
    # 12 is a multiple of both 3 and 4 -> squared
    assert sum_squares([0] * 12 + [3]) == 9


def test_mixed_indices():
    # indices 0..8 -> 0:2^2=4, 1:3, 2:4, 3:5^2=25, 4:6^3=216, 5:7, 6:8^2=64, 7:9
    assert sum_squares([2, 3, 4, 5, 6, 7, 8, 9]) == 4 + 3 + 4 + 25 + 216 + 7 + 64 + 9


def test_negative_values_at_squares_and_cubes():
    # index 3 squared -> 16, index 4 cubed -> -8
    assert sum_squares([0, 0, 0, -4, -2]) == 16 - 8


def test_all_negatives_short():
    # index 0 -> 9, index 1 -> -1, index 2 -> -2
    assert sum_squares([-3, -1, -2]) == 6


def test_zeros_only():
    assert sum_squares([0, 0, 0, 0, 0, 0]) == 0


def test_larger_list():
    lst = [1] * 13
    # indices: 0 -> 1, 1 -> 1, 2 -> 1, 3 -> 1, 4 -> 1, 5 -> 1, 6 -> 1, 7 -> 1,
    # 8 -> 1, 9 -> 1 (multiple of 3 -> squared 1), 12 -> 1 (squared 1)
    assert sum_squares(lst) == 13


def test_multiples_of_three_and_four_boundaries():
    assert sum_squares([0] * 15 + [2]) == 4  # 15 squared
    assert sum_squares([0] * 16 + [2]) == 8  # 16 cubed
    assert sum_squares([0] * 17 + [2]) == 2  # 17 unchanged
