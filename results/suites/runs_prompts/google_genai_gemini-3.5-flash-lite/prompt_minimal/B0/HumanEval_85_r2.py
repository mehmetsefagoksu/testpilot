import pytest
from solution import add

def test_add_example():
    # Given example: [4, 2, 6, 7]
    # Indices: 0: 4, 1: 2 (odd index, even element), 2: 6, 3: 7 (odd index, odd element)
    # Result: 2
    assert add([4, 2, 6, 7]) == 2

def test_add_no_matching_elements():
    # Odd indices contain odd numbers or even indices contain even numbers
    assert add([1, 2, 3, 4]) == 0
    assert add([2, 3, 4, 5]) == 0

def test_add_multiple_matching_elements():
    # Index 1: 4 (even), Index 3: 6 (even) -> 4 + 6 = 10
    assert add([1, 4, 3, 6, 5]) == 10

def test_add_single_element():
    # List has only one element (index 0), no odd indices
    assert add([10]) == 0

def test_add_all_matching():
    # Index 1: 2, Index 3: 4 -> 2 + 4 = 6
    assert add([1, 2, 3, 4, 5]) == 6

def test_add_negative_numbers():
    # Index 1: -2 (even), Index 3: -4 (even) -> -2 + -4 = -6
    assert add([1, -2, 3, -4, 5]) == -6
