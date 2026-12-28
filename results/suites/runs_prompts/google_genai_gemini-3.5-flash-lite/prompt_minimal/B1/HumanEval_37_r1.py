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

def test_even_length():
    # even indices: [9, 1, 5] -> sorted: [1, 5, 9]
    # odd indices: [2, 8, 3]
    # result should interleave: [1, 2, 5, 8, 9, 3]
    assert sort_even([9, 2, 1, 8, 5, 3]) == [1, 2, 5, 8, 9, 3]
