from solution import *

def test_add_example():
    # Example from docstring: 
    # indices: 0(4), 1(2), 2(6), 3(7)
    # odd indices: 1 (value 2, even), 3 (value 7, odd)
    # sum of even elements at odd indices = 2
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    # Length 1, no odd indices
    assert add([10]) == 0

def test_add_two_elements():
    # Indices: 0(1), 1(2)
    # Odd index 1 has value 2 (even) -> sum = 2
    assert add([1, 2]) == 2

def test_add_two_elements_odd_at_odd_index():
    # Indices: 0(1), 1(3)
    # Odd index 1 has value 3 (odd) -> sum = 0
    assert add([1, 3]) == 0

def test_add_multiple_odd_indices():
    # Indices: 
    # 0: 5
    # 1: 4 (even -> included)
    # 2: 5
    # 3: 6 (even -> included)
    # 4: 5
    # 5: 8 (even -> included)
    # Sum: 4 + 6 + 8 = 18
    assert add([5, 4, 5, 6, 5, 8]) == 18

def test_add_mixed_parity_at_odd_indices():
    # Indices:
    # 1: 3 (odd, ignored)
    # 3: 4 (even, included)
    # 5: 5 (odd, ignored)
    # Sum = 4
    assert add([0, 3, 0, 4, 0, 5]) == 4

def test_add_negative_numbers():
    # Indices:
    # 1: -2 (even -> included)
    # 3: -4 (even -> included)
    # Sum = -6
    assert add([0, -2, 0, -4]) == -6

def test_add_zero_values():
    # Indices:
    # 1: 0 (even -> 0 % 2 == 0, included)
    assert add([1, 0, 3]) == 0
