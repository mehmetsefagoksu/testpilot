from solution import *

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_no_even_at_odd_indices():
    assert add([1, 3, 5, 7]) == 0

def test_all_even_at_odd_indices():
    assert add([1, 2, 3, 4]) == 6

def test_single_element():
    assert add([5]) == 0
    assert add([4]) == 0

def test_odd_length_list():
    assert add([1, 2, 3, 4, 5]) == 6

def test_negative_numbers():
    assert add([-1, -2, -3, -4]) == -6
    assert add([1, -2, 3, -4]) == -6
