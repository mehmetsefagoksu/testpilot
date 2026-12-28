from solution import *


def test_example_basic():
    assert sum_squares([1, 2, 3]) == 6


def test_example_empty():
    assert sum_squares([]) == 0


def test_example_negative():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_index_zero_is_multiple_of_three():
    # index 0 -> 0 % 3 == 0, so squared
    assert sum_squares([3]) == 9


def test_single_element_negative():
    # index 0 -> squared
    assert sum_squares([-4]) == 16


def test_all_index_zero_squared():
    # only index 0 (3^2 = 9)
    assert sum_squares([3, 10]) == 9 + 10


def test_index_three_squared():
    # indices 0,1,2,3: 0 -> sq, 1 -> unchanged, 2 -> unchanged, 3 -> sq
    assert sum_squares([2, 5, 7, 3]) == 4 + 5 + 7 + 9


def test_index_four_cubed():
    # index 4 is multiple of 4 and not multiple of 3 -> cubed
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_index_four_cubed_negative():
    # index 4 -> (-2)^3 = -8
    assert sum_squares([0, 0, 0, 0, -2]) == -8


def test_index_twelve_both_multiple_squared_not_cubed():
    # index 12 is multiple of both 3 and 4 -> squared (3 branch wins)
    result = sum_squares([0] * 12 + [5])
    assert result == 25


def test_index_eight_cubed():
    # index 8 is multiple of 4, not 3 -> cubed
    result = sum_squares([0] * 8 + [3])
    assert result == 27


def test_index_six_squared():
    # index 6 is multiple of 3 -> squared
    result = sum_squares([0] * 6 + [4])
    assert result == 16


def test_mixed_indices():
    # indices: 0->sq, 1->same, 2->same, 3->sq, 4->cube, 5->same, 6->sq, 7->same, 8->cube
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    expected = (
        1 ** 2       # index 0: 1
        + 2          # index 1: 2
        + 3          # index 2: 3
        + 4 ** 2     # index 3: 16
        + 5 ** 3     # index 4: 125
        + 6          # index 5: 6
        + 7 ** 2     # index 6: 49
        + 8          # index 7: 8
        + 9 ** 3     # index 8: 729
    )
    assert sum_squares(lst) == expected
    assert expected == 1 + 2 + 3 + 16 + 125 + 6 + 49 + 8 + 729


def test_zeros():
    assert sum_squares([0, 0, 0, 0, 0]) == 0


def test_zeros_different_length():
    assert sum_squares([0] * 20) == 0


def test_negative_indices_values():
    # index 0 -> (-1)^2 = 1; index 4 -> (-1)^3 = -1
    assert sum_squares([-1, 0, 0, 0, -1]) == 0


def test_large_list_values():
    lst = [2] * 13
    expected = 0
    for i, v in enumerate(lst):
        if i % 3 == 0:
            expected += v ** 2
        elif i % 4 == 0:
            expected += v ** 3
        else:
            expected += v
    assert sum_squares(lst) == expected


def test_does_not_mutate_input():
    lst = [1, 2, 3, 4, 5]
    original = list(lst)
    sum_squares(lst)
    assert lst == original


def test_two_elements():
    # index 0 squared, index 1 unchanged
    assert sum_squares([4, 5]) == 16 + 5


def test_index_twenty_four_both_multiples():
    # index 24 is multiple of both 3 and 4 -> squared
    result = sum_squares([0] * 24 + [6])
    assert result == 36


def test_index_sixteen_cubed():
    # index 16 multiple of 4, not 3 -> cubed
    result = sum_squares([0] * 16 + [2])
    assert result == 8


def test_negative_result():
    # index 4 cubed with negative value gives negative sum
    assert sum_squares([0, 0, 0, 0, -3, -5]) == -27 - 5


def test_branch_boundaries():
    # index 11: neither -> unchanged; index 12: multiple of 3 & 4 -> squared
    lst = [1] * 13
    lst[11] = 100
    lst[12] = 10
    # index 0,3,6,9,12 squared (5 values of 1 -> 5, plus 10^2=100)
    # index 4,8 cubed (2 values of 1 -> 2)
    # index 1,2,5,7,10,11 unchanged (5 ones + 100)
    expected = 5 + 100 + 2 + (1 + 1 + 1 + 1 + 1 + 100)
    assert sum_squares(lst) == expected
