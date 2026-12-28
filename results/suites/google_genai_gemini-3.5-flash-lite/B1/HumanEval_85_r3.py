from solution import *

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_single_element():
    assert add([5]) == 0

def test_odd_indices_even_elements():
    # indices: 0, 1, 2, 3
    # elements at odd indices (1 and 3): 10 (even), 4 (even)
    assert add([1, 10, 3, 4]) == 14

def test_odd_indices_odd_elements():
    # indices: 1, 3 -> values: 3, 5 (both odd)
    assert add([1, 3, 2, 5]) == 0

def test_mixed_elements():
    # index 1: 2 (even) -> +2
    # index 3: 3 (odd) -> ignore
    # index 5: 8 (even) -> +8
    assert add([1, 2, 3, 3, 5, 8]) == 10

def test_negative_numbers():
    # index 1: -2 (even) -> -2
    # index 3: -4 (even) -> -4
    assert add([0, -2, 0, -4]) == -6
