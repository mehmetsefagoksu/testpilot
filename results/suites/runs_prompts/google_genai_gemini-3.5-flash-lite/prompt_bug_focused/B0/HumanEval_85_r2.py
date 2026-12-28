from solution import *

def test_add_example():
    # Example from docstring: 
    # indices: 0(4), 1(2), 2(6), 3(7)
    # odd indices: 1 (value 2, even), 3 (value 7, odd)
    # sum of even elements at odd indices = 2
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    # Length 1 list: no odd indices to check
    assert add([5]) == 0
    assert add([4]) == 0

def test_add_two_elements():
    # Indices: 0, 1
    # Odd index is 1
    assert add([1, 2]) == 2  # index 1 has 2 (even) -> included
    assert add([1, 3]) == 0  # index 1 has 3 (odd) -> excluded

def test_add_multiple_odd_indices():
    # Indices: 0(1), 1(2), 2(3), 3(4), 4(5), 5(6)
    # Odd indices: 1(2), 3(4), 5(6) - all are even numbers
    assert add([1, 2, 3, 4, 5, 6]) == 2 + 4 + 6

def test_add_mixed_even_odd_at_odd_indices():
    # Indices: 0(0), 1(2), 2(0), 3(3), 4(0), 5(4), 6(0), 7(5)
    # Odd indices: 
    # idx 1: 2 (even) -> +2
    # idx 3: 3 (odd) -> skip
    # idx 5: 4 (even) -> +4
    # idx 7: 5 (odd) -> skip
    assert add([0, 2, 0, 3, 0, 4, 0, 5]) == 6

def test_add_negative_numbers():
    # Test negative values and negative even numbers at odd indices
    # Indices: 0(-2), 1(-4), 2(-6), 3(-8)
    # Odd indices: 1(-4, even), 3(-8, even)
    assert add([-2, -4, -6, -8]) == -12

def test_add_zero_values():
    # Zero is even
    # Indices: 0(1), 1(0), 2(3), 3(0)
    # Odd indices: 1(0, even), 3(0, even)
    assert add([1, 0, 3, 0]) == 0
