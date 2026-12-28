import pytest
from solution import smallest_change

def test_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4

def test_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1

def test_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_empty_array():
    assert smallest_change([]) == 0

def test_single_element():
    assert smallest_change([1]) == 0

def test_two_elements_equal():
    assert smallest_change([5, 5]) == 0

def test_two_elements_different():
    assert smallest_change([5, 6]) == 1
