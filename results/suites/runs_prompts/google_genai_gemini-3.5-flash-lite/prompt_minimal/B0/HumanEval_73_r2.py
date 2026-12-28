import pytest
from solution import smallest_change

def test_smallest_change_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4

def test_smallest_change_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1

def test_smallest_change_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_smallest_change_already_palindrome():
    assert smallest_change([1, 2, 2, 1]) == 0
    assert smallest_change([5]) == 0

def test_smallest_change_empty_array():
    assert smallest_change([]) == 0

def test_smallest_change_all_different():
    assert smallest_change([1, 2, 3, 4, 5]) == 2

def test_smallest_change_even_length():
    assert smallest_change([1, 2, 3, 4]) == 2
