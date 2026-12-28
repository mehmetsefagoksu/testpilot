import pytest
from solution import add

def test_add_example():
    # Example from docstring: indices 1 and 3 are 2 and 7. Even is 2.
    assert add([4, 2, 6, 7]) == 2

def test_add_no_even_at_odd_indices():
    # Odd indices contain odd numbers
    assert add([1, 3, 5, 7]) == 0

def test_add_multiple_even_at_odd_indices():
    # Indices: 0(1), 1(4), 2(3), 3(6), 4(5), 5(8)
    # Odd indices are 1, 3, 5 with values 4, 6, 8 (all even)
    assert add([1, 4, 3, 6, 5, 8]) == 18

def test_add_mixed_at_odd_indices():
    # Indices: 0(10), 1(4), 2(20), 3(5), 4(30), 5(8)
    # Odd indices are 1(4), 3(5), 5(8). Even ones are 4 and 8.
    assert add([10, 4, 20, 5, 30, 8]) == 12

def test_add_single_element():
    # Length 1, no odd indices
    assert add([5]) == 0

def test_add_two_elements():
    # Index 1 is even
    assert add([1, 4]) == 4

def test_add_two_elements_odd():
    # Index 1 is odd
    assert add([1, 3]) == 0
