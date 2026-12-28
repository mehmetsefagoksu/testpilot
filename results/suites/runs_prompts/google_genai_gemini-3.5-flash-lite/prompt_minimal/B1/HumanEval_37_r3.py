import pytest
from solution import sort_even

def test_sort_even_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_sort_even_empty_and_single():
    assert sort_even([]) == []
    assert sort_even([42]) == [42]

def test_sort_even_longer_list():
    assert sort_even([7, 2, 1, 4, 5, 6]) == [1, 2, 5, 4, 7, 6]

def test_sort_even_odd_length():
    assert sort_even([9, 2, 7, 4, 5]) == [5, 2, 7, 4, 9]
