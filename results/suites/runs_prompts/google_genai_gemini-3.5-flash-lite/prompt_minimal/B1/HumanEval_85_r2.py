import pytest
from solution import add

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_odd_indices_even_elements():
    # Index 1: 2 (even), Index 3: 4 (even) -> 2 + 4 = 6
    assert add([1, 2, 3, 4]) == 6

def test_odd_indices_odd_elements():
    # Index 1: 3 (odd), Index 3: 5 (odd) -> sum is 0
    assert add([1, 3, 5, 7]) == 0

def test_single_element():
    assert add([4]) == 0

def test_empty_indices_checked():
    # Index 1 is odd value (3), Index 3 is even value (4) -> sum is 4
    assert add([1, 3, 1, 4]) == 4
