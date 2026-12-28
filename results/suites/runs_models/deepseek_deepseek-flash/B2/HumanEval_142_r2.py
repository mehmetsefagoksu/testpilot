from solution import *


def test_docstring_example_1():
    assert sum_squares([1, 2, 3]) == 6


def test_docstring_example_empty():
    assert sum_squares([]) == 0


def test_docstring_example_negative():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_single_element():
    # index 0 is a multiple of 3 -> squared
    assert sum_squares([5]) == 25


def test_single_zero():
    assert sum_squares([0]) == 0


def test_negative_single_squared():
    assert sum_squares([-4]) == 16


def test_all_zeros():
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0


def test_indices_cubed():
    # length 5: indices 0,1,2,3,4 -> 0:sq, 1:same, 2:same, 3:sq, 4:cube
    lst = [1, 2, 3, 4, 5]
    # 1**2 + 2 + 3 + 4**2 + 5**3 = 1 + 2 + 3 + 16 + 125 = 147
    assert sum_squares(lst) == 147


def test_index_12_is_multiple_of_both():
    # index 12 is a multiple of 3 and 4 -> squared (multiple of 3 takes priority)
    lst = [1] * 13
    # indices 0,3,6,9,12 squared -> 5*1 = 5
    # indices 4,8 cubed -> 2*1 = 2
    # others (1,2,5,7,10,11) unchanged -> 6
    assert sum_squares(lst) == 13


def test_index_12_priority_with_distinct_values():
    lst = [0] * 13
    lst[12] = 2
    # index 12 -> squared: 4
    assert sum_squares(lst) == 4


def test_index_16_is_cubed():
    lst = [0] * 17
    lst[16] = 3
    # 16 % 3 == 1, 16 % 4 == 0 -> cubed: 27
    assert sum_squares(lst) == 27


def test_unchanged_indices_negatives():
    lst = [0, -2, -3, 0, 0, -5, 0, -7, 0]
    # index 1 -> -2, 2 -> -3, 5 -> -5, 7 -> -7 ; rest zero
    assert sum_squares(lst) == -17


def test_negative_values_cubed():
    lst = [0, 0, 0, 0, -2]
    # index 4 -> cube: -8
    assert sum_squares(lst) == -8


def test_negative_values_squared():
    lst = [0, 0, 0, -3]
    # index 3 -> square: 9
    assert sum_squares(lst) == 9


def test_longer_sequence():
    lst = list(range(1, 15))
    # i:0 -> 1**2=1
    # i:1 -> 2
    # i:2 -> 3
    # i:3 -> 4**2=16
    # i:4 -> 5**3=125
    # i:5 -> 6
    # i:6 -> 7**2=49
    # i:7 -> 8
    # i:8 -> 9**3=729
    # i:9 -> 10**2=100
    # i:10 -> 11
    # i:11 -> 12
    # i:12 -> 13**2=169
    # i:13 -> 14
    expected = 1 + 2 + 3 + 16 + 125 + 6 + 49 + 8 + 729 + 100 + 11 + 12 + 169 + 14
    assert sum_squares(lst) == expected


def test_does_not_mutate_input():
    lst = [1, 2, 3, 4, 5]
    original = list(lst)
    sum_squares(lst)
    assert lst == original
