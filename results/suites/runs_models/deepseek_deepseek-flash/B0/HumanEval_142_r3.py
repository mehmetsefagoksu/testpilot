from solution import *

def test_empty_list():
    assert sum_squares([]) == 0

def test_single_element_index_0_squared():
    assert sum_squares([3]) == 9

def test_example_list_1_2_3():
    assert sum_squares([1, 2, 3]) == 6

def test_example_negatives():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_index_0_is_squared():
    # index 0 is a multiple of 3 and 4, but multiple of 3 takes priority -> squared
    assert sum_squares([4]) == 16

def test_index_3_squared_not_cubed():
    # index 3 is multiple of 3 -> squared
    assert sum_squares([0, 0, 0, 2]) == 4

def test_index_4_cubed():
    # index 4 is multiple of 4 and not 3 -> cubed
    assert sum_squares([0, 0, 0, 0, 2]) == 8

def test_index_6_squared():
    # index 6 is multiple of 3 -> squared
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9

def test_index_8_cubed():
    # index 8 is multiple of 4 and not 3 -> cubed
    lst = [0] * 9
    lst[8] = 2
    assert sum_squares(lst) == 8

def test_index_12_is_multiple_of_both_squared():
    # 12 is multiple of 3 and 4 -> squared
    lst = [0] * 13
    lst[12] = 3
    assert sum_squares(lst) == 9

def test_unchanged_indices():
    # index 1, 2, 5, 7 are neither multiple of 3 nor 4
    lst = [1, 2, 3, 0, 0, 4, 0, 5]
    # index 0: 1^2=1; index 1:2; index 2:3; index 3:0^2=0; index 4:0^3=0;
    # index 5:4; index 6:0^2=0; index 7:5
    assert sum_squares(lst) == 1 + 2 + 3 + 0 + 0 + 4 + 0 + 5

def test_negative_cubed_index_4():
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8

def test_negative_squared_index_3():
    lst = [0, 0, 0, -3]
    assert sum_squares(lst) == 9

def test_zeros():
    assert sum_squares([0, 0, 0, 0, 0]) == 0

def test_large_list_mixed():
    lst = [1, 1, 1, 2, 3, 1, 4, 1, 2, 1, 1, 1, 5]
    # i=0 -> 1^2=1
    # i=1 -> 1
    # i=2 -> 1
    # i=3 (mult 3) -> 2^2=4
    # i=4 (mult 4, not 3) -> 3^3=27
    # i=5 -> 1
    # i=6 (mult 3) -> 4^2=16
    # i=7 -> 1
    # i=8 (mult 4, not 3) -> 2^3=8
    # i=9 (mult 3) -> 1^2=1
    # i=10 -> 1
    # i=11 -> 1
    # i=12 (mult 3) -> 5^2=25
    expected = 1 + 1 + 1 + 4 + 27 + 1 + 16 + 1 + 8 + 1 + 1 + 1 + 25
    assert sum_squares(lst) == expected

def test_does_not_mutate_input():
    lst = [1, 2, 3, 4]
    original = list(lst)
    sum_squares(lst)
    assert lst == original

def test_single_negative_zero_index():
    assert sum_squares([-4]) == 16
