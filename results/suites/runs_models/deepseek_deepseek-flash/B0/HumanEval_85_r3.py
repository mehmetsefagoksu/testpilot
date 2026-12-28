from solution import *

def test_add_example():
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    assert add([4]) == 0
    assert add([5]) == 0

def test_add_all_even_at_odd_indices():
    assert add([1, 2, 3, 4, 5, 6]) == 12

def test_add_odd_elements_at_odd_indices():
    assert add([1, 3, 5, 7]) == 0

def test_add_mixed():
    assert add([0, 1, 0, 2, 0, 3, 0, 4]) == 6

def test_add_negatives():
    assert add([1, -2, 3, -4, 5, -6]) == -12

def test_add_negative_odd():
    assert add([1, -3, 3, -5]) == 0

def test_add_zeros_at_odd_indices():
    assert add([1, 0, 3, 0, 5, 0]) == 0

def test_add_even_indices_ignored():
    assert add([2, 1, 4, 3, 6, 5, 8]) == 0

def test_add_two_elements():
    assert add([1, 2]) == 2
    assert add([2, 1]) == 0
    assert add([2, 0]) == 0

def test_add_three_elements():
    assert add([1, 2, 3]) == 2
    assert add([1, 3, 5]) == 0

def test_add_large_values():
    assert add([0, 1000000, 0, 2000000]) == 3000000
