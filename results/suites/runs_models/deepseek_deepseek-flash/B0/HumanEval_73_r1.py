from solution import *

def test_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4

def test_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1

def test_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_empty_array():
    assert smallest_change([]) == 0

def test_single_element():
    assert smallest_change([5]) == 0

def test_two_elements_equal():
    assert smallest_change([1, 1]) == 0

def test_two_elements_different():
    assert smallest_change([1, 2]) == 1

def test_three_elements_mismatched_pairs():
    # arr[0] == 1, arr[2] == 3 -> mismatch, middle ignored
    assert smallest_change([1, 2, 3]) == 1

def test_all_same_elements():
    assert smallest_change([7, 7, 7, 7, 7, 7]) == 0

def test_all_different_elements():
    # [1, 2, 3, 4] -> pairs (1,4) and (2,3) mismatch -> 2
    assert smallest_change([1, 2, 3, 4]) == 2

def test_palindrome_even_length():
    assert smallest_change([1, 2, 2, 1]) == 0

def test_palindrome_with_negatives():
    assert smallest_change([-1, -2, -3, -2, -1]) == 0

def test_mismatch_with_negative_values():
    assert smallest_change([-1, 2, 3, -1]) == 1

def test_zeros():
    assert smallest_change([0, 0, 0]) == 0

def test_zero_mismatch():
    assert smallest_change([0, 1, 1]) == 1

def test_even_length_single_pair_mismatch():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3

def test_even_length_one_mismatch():
    assert smallest_change([1, 2, 3, 3, 2, 9]) == 1

def test_long_palindrome():
    assert smallest_change(list(range(10)) + list(range(9, -1, -1))) == 0

def test_middle_element_mismatch_irrelevant():
    # odd length: middle element can be anything
    assert smallest_change([1, 2, 999, 2, 1]) == 0

def test_only_outer_mismatch():
    assert smallest_change([1, 2, 2, 1, 5]) == 1

def test_alternating_elements():
    # [1, 2, 1, 2] -> (1,2) mismatch, (2,1) mismatch -> 2
    assert smallest_change([1, 2, 1, 2]) == 2

def test_nested_duplicates():
    assert smallest_change([1, 1, 2, 1, 1]) == 0

def test_symmetric_with_duplicates():
    assert smallest_change([4, 4, 4, 4]) == 0

def test_two_different_negative_and_positive():
    assert smallest_change([-5, 5]) == 1

def test_even_length_all_mismatch_with_negatives():
    assert smallest_change([-1, -2, 2, 1]) == 2

def test_odd_length_all_mismatch_with_negatives():
    # [-1, -2, 0, 2, 1] -> pairs (-1, 1) match, (-2, 2) mismatch -> 1
    assert smallest_change([-1, -2, 0, 2, 1]) == 1
