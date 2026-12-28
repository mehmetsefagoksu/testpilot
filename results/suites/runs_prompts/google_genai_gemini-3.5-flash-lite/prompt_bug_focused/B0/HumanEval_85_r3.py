from solution import add
import pytest

def test_add_basic_example():
    # Example from docstring: indices: 0->4, 1->2 (odd index, even), 2->6, 3->7. Result = 2
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    # Length 1, no odd indices
    assert add([5]) == 0

def test_add_two_elements():
    # Index 1 is odd, element is 4 (even) -> sum = 4
    assert add([1, 4]) == 4

def test_add_two_elements_odd_value():
    # Index 1 is odd, element is 5 (odd) -> sum = 0
    assert add([1, 5]) == 0

def test_add_multiple_odd_indices_mixed():
    # Indices:
    # 0: 10 (even)
    # 1: 3  (odd index, odd value) -> skip
    # 2: 20 (even)
    # 3: 4  (odd index, even value) -> keep (4)
    # 4: 30 (even)
    # 5: 6  (odd index, even value) -> keep (6)
    assert add([10, 3, 20, 4, 30, 6]) == 10

def test_add_negative_integers():
    # Index 1: -2 (odd index, even) -> keep (-2)
    # Index 3: -4 (odd index, even) -> keep (-4)
    # Index 2: -6 (even index, even) -> skip
    assert add([1, -2, -6, -4]) == -6

def test_add_zeros():
    # Index 1: 0 (even) -> keep (0)
    # Index 3: 0 (even) -> keep (0)
    assert add([1, 0, 3, 0]) == 0
