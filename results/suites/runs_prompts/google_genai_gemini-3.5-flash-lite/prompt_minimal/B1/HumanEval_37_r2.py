import pytest
from solution import sort_even

def test_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]

def test_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_empty_list():
    assert sort_even([]) == []

def test_single_element():
    assert sort_even([42]) == [42]

def test_longer_list():
    assert sort_even([7, 2, 5, 4, 3, 6, 1]) == [1, 2, 3, 4, 5, 6, 7]
