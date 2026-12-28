import pytest
from solution import add

def test_add_example():
    # Example from docstring: indices 1 and 3 are 2 and 7. Even element at odd index is 2.
    assert add([4, 2, 6, 7]) == 2

def test_add_no_even_at_odd_indices():
    # Odd indices contain odd numbers
    assert add([1, 3, 5, 7]) == 0

def test_add_multiple_even_at_odd_indices():
    # Indices: 0: 1, 1: 4 (even), 2: 3, 3: 6 (even) -> 4 + 6 = 10
    assert add([1, 4, 3, 6]) == 10

def test_add_short_list():
    # List with length 1 or 2 where no odd indices have even elements
    assert add([5]) == 0
    assert add([5, 3]) == 0
    assert add([5, 4]) == 4

def test_add_all_even():
    # All elements are even, sum those at odd indices (indices 1, 3)
    assert add([2, 4, 6, 8]) == 12

def test_add_negative_numbers():
    # Including negative numbers in the list
    # Odd indices: index 1 -> -2 (even), index 3 -> -4 (even) -> (-2) + (-4) = -6
    assert add([1, -2, 3, -4]) == -6
