from solution import *


def test_docstring_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_empty_list():
    assert sum_squares([]) == 0


def test_single_element_index_zero_squared():
    assert sum_squares([3]) == 9
    assert sum_squares([-2]) == 4
    assert sum_squares([0]) == 0


def test_index_zero_multiple_of_three_and_four_squared():
    # index 0 is a multiple of both 3 and 4 -> squared (not cubed)
    assert sum_squares([2, 0, 0, 0]) == 4


def test_indices_not_multiple_of_3_or_4_unchanged():
    # indices 1 and 2 stay unchanged
    assert sum_squares([0, 5, 7]) == 12


def test_index_three_squared():
    assert sum_squares([0, 0, 0, 4]) == 16
    assert sum_squares([0, 0, 0, -3]) == 9


def test_index_four_cubed():
    assert sum_squares([0, 0, 0, 0, 2]) == 8
    assert sum_squares([0, 0, 0, 0, -2]) == -8


def test_index_six_squared():
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9


def test_index_eight_cubed():
    # 8 % 4 == 0 and 8 % 3 != 0
    assert sum_squares([0] * 8 + [3]) == 27


def test_index_twelve_multiple_of_both_squared():
    # 12 % 3 == 0 -> squared (branch order matters)
    assert sum_squares([0] * 12 + [2]) == 4


def test_index_sixteen_cubed():
    # 16 % 4 == 0 and 16 % 3 != 0
    assert sum_squares([0] * 16 + [5]) == 125


def test_index_twenty_one_squared():
    # 21 % 3 == 0 and 21 % 4 != 0
    assert sum_squares([0] * 21 + [3]) == 9


def test_mixed_list_long():
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    expected = (
        1 ** 2     # idx0  0 % 3 == 0
        + 2        # idx1
        + 3        # idx2
        + 4 ** 2   # idx3  3 % 3 == 0
        + 5 ** 3   # idx4  4 % 4 == 0
        + 6        # idx5
        + 7 ** 2   # idx6  6 % 3 == 0
        + 8        # idx7
        + 9 ** 3   # idx8  8 % 4 == 0
        + 10 ** 2  # idx9  9 % 3 == 0
        + 11       # idx10
        + 12       # idx11
        + 13 ** 2  # idx12 12 % 3 == 0
    )
    assert sum_squares(lst) == expected
    assert expected == 1231


def test_negatives_and_zeros():
    assert sum_squares([-1, -2, -3, -4, -5, -6, -7, -8, -9]) == (
        1 + (-2) + (-3) + 16 + (-125) + (-6) + 49 + (-8) + (-729)
    )


def test_all_zeros_long():
    assert sum_squares([0] * 25) == 0


def test_no_mutation_of_input():
    lst = [1, 2, 3, 4, 5]
    snapshot = list(lst)
    sum_squares(lst)
    assert lst == snapshot
