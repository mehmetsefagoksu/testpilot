from solution import *

def test_sort_even_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_sort_even_empty():
    assert sort_even([]) == []

def test_sort_even_single_element():
    assert sort_even([42]) == [42]

def test_sort_even_two_elements():
    assert sort_even([10, 5]) == [10, 5]
    assert sort_even([20, 5, 10]) == [10, 5, 20]

def test_sort_even_unsorted_evens():
    assert sort_even([4, 1, 3, 2, 1]) == [1, 1, 3, 2, 4]
