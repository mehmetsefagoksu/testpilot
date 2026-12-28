from solution import *

def test_add_example():
    # Example from docstring: indices: 0(4), 1(2), 2(6), 3(7)
    # Odd indices are 1 and 3. Elements are 2 and 7.
    # Even element at odd index: 2.
    assert add([4, 2, 6, 7]) == 2

def test_add_no_matching_elements():
    # Odd indices contain odd numbers or even numbers at even indices only
    assert add([2, 3, 4, 5]) == 0

def test_add_multiple_matches():
    # Indices: 0(1), 1(4), 2(2), 3(6), 4(3)
    # Odd indices: 1(4), 3(6). Both are even. Sum = 4 + 6 = 10.
    assert add([1, 4, 2, 6, 3]) == 10

def test_add_single_element():
    # Length 1 list has no odd indices (range(1, 1, 2) is empty)
    assert add([4]) == 0

def test_add_negative_numbers():
    # Odd indices with negative even numbers
    # Indices: 0(1), 1(-2), 2(3), 3(-4)
    # Odd indices: 1(-2), 3(-4). Both even. Sum = -2 + (-4) = -6.
    assert add([1, -2, 3, -4]) == -6

def test_add_zeros():
    # Zeros at odd indices
    assert add([1, 0, 3, 0]) == 0
