from solution import *

def test_docstring_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_empty_list():
    assert sum_squares([]) == 0

def test_single_element():
    assert sum_squares([5]) == 25
    assert sum_squares([-3]) == 9
    assert sum_squares([0]) == 0

def test_index_zero_is_squared():
    assert sum_squares([2]) == 4
    assert sum_squares([2, 3]) == 4 + 3

def test_index_multiple_of_three_squared():
    # indices 0 and 3 squared; index 4 cubed; others unchanged
    lst = [1, 2, 3, 4, 5, 6, 7, 8]
    # i=0 -> 1, i=1 -> 2, i=2 -> 3, i=3 -> 16, i=4 -> 125, i=5 -> 6, i=6 -> 49, i=7 -> 8
    assert sum_squares(lst) == 1 + 2 + 3 + 16 + 125 + 6 + 49 + 8

def test_index_four_cubed():
    lst = [0, 0, 0, 0, 2]
    assert sum_squares(lst) == 8

def test_multiple_of_twelve_squared_not_cubed():
    lst = [0] * 12 + [3]
    # i=12 is divisible by both 3 and 4 -> squared
    assert sum_squares(lst) == 9

def test_multiple_of_twelve_squared_not_cubed_larger():
    lst = [0] * 24 + [2]
    assert sum_squares(lst) == 4

def test_all_indices_in_range():
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    total = 0
    for i, v in enumerate(lst):
        if i % 3 == 0:
            total += v ** 2
        elif i % 4 == 0:
            total += v ** 3
        else:
            total += v
    assert sum_squares(lst) == total

def test_negative_values_cubed():
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8

def test_negative_values_squared():
    assert sum_squares([-4]) == 16
    assert sum_squares([0, 0, 0, -2]) == 4

def test_zeros():
    assert sum_squares([0] * 20) == 0

def test_unchanged_indices():
    # index 1 -> -1 unchanged, index 2 -> -2 unchanged, index 11 -> 3 unchanged
    lst = [0, -1, -2, 0, 0, 0, 0, 0, 0, 0, 0, 3]
    assert sum_squares(lst) == -1 - 2 + 3

def test_unchanged_indices_nonzero_transformed():
    # index 0 -> 1 squared = 1; index 11 -> 2 unchanged
    lst = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
    assert sum_squares(lst) == 1 + 2

def test_large_list():
    lst = [1] * 13
    # squares/cubes/unchanged of 1 all equal 1
    assert sum_squares(lst) == 13

def test_large_list_values():
    lst = [2] * 13
    total = 0
    for i in range(13):
        if i % 3 == 0:
            total += 4
        elif i % 4 == 0:
            total += 8
        else:
            total += 2
    assert sum_squares(lst) == total

def test_does_not_mutate_input():
    lst = [1, 2, 3, 4, 5]
    copy = list(lst)
    sum_squares(lst)
    assert lst == copy

def test_return_type_is_int():
    assert isinstance(sum_squares([1, 2, 3]), int)

def test_negative_and_positive_mix():
    lst = [-1, -5, 2, -1, -5]
    # i=0 -> 1, i=1 -> -5, i=2 -> 2, i=3 -> 1, i=4 -> -125
    assert sum_squares(lst) == 1 - 5 + 2 + 1 - 125
