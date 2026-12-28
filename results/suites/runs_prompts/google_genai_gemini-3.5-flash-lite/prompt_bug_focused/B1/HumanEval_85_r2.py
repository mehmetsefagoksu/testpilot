from solution import *

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_odd_indices_even_elements():
    # Index 1: 2 (even), Index 3: 4 (even) -> 2 + 4 = 6
    assert add([1, 2, 3, 4]) == 6

def test_odd_indices_odd_elements():
    # Index 1: 3 (odd), Index 3: 5 (odd) -> 0
    assert add([1, 3, 3, 5]) == 0

def test_single_element():
    assert add([4]) == 0

def test_two_elements():
    # Index 1 is even (4)
    assert add([1, 4]) == 4
    # Index 1 is odd (3)
    assert add([1, 3]) == 0

def test_negative_numbers():
    # Index 1: -2 (even), Index 3: -4 (even) -> -2 + -4 = -6
    assert add([1, -2, 3, -4]) == -6

def test_mixed_even_odd_indices():
    # Index 1: 2 (even, counted)
    # Index 3: 3 (odd, ignored)
    # Index 5: 6 (even, counted)
    # 2 + 6 = 8
    assert add([0, 2, 4, 3, 6, 6]) == 8
