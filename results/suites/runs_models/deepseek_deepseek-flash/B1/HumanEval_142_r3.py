from solution import *


def test_docstring_example_1():
    assert sum_squares([1, 2, 3]) == 6


def test_docstring_example_2():
    assert sum_squares([]) == 0


def test_docstring_example_3():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_single_element():
    # index 0 is a multiple of 3 -> squared
    assert sum_squares([5]) == 25
    assert sum_squares([-3]) == 9
    assert sum_squares([0]) == 0


def test_squared_indices():
    # indices 0, 3, 6, 9 -> squared
    assert sum_squares([1, 1, 1, 2, 1, 1, 3, 1, 1, 4]) == 1 + 1 + 1 + 4 + 1 + 1 + 9 + 1 + 1 + 16


def test_cubed_indices():
    # indices 4 and 8 (multiples of 4, not multiples of 3) -> cubed
    assert sum_squares([0, 0, 0, 0, 2, 0, 0, 0, 3]) == 8 + 27


def test_mixed_all_branches():
    # indices: 0 (sq), 1 (plain), 2 (plain), 3 (sq), 4 (cube),
    #          5 (plain), 6 (sq), 7 (plain), 8 (cube)
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    expected = 1 + 2 + 3 + 16 + 125 + 6 + 49 + 8 + 729
    assert sum_squares(lst) == expected


def test_negative_values_cubed():
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8


def test_negative_values_squared():
    lst = [-4, 0, 0, 0, -1]
    assert sum_squares(lst) == 16 + (-1)


def test_zeros():
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0


def test_input_not_mutated():
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    original = list(lst)
    sum_squares(lst)
    assert lst == original


def test_plain_entries_preserved():
    # only plain indices 1, 2, 5, 7 present here with big values
    lst = [0, 100, -50, 0, 0, 7, 0, -9]
    # index 1: 100, 2: -50, 3: 0**2, 4: 0**3, 5: 7, 6: 0**2, 7: -9
    assert sum_squares(lst) == 0 + 100 + (-50) + 0 + 0 + 7 + 0 + (-9)


def test_larger_list_branch_selection():
    lst = list(range(1, 25))
    total = 0
    for i, v in enumerate(lst):
        if i % 3 == 0:
            total += v ** 2
        elif i % 4 == 0:
            total += v ** 3
        else:
            total += v
    assert sum_squares(lst) == total


def test_length_two():
    assert sum_squares([3, 4]) == 9 + 4


def test_length_four():
    # indices 0(sq), 1, 2, 3(sq)
    assert sum_squares([2, 3, 4, 5]) == 4 + 3 + 4 + 25
