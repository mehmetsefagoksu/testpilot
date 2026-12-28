import pytest
from solution import add

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_odd_indices_even_elements():
    # Index 1: 2 (even), Index 3: 4 (even) -> sum = 6
    assert add([1, 2, 3, 4]) == 6

def test_odd_indices_odd_elements():
    # Index 1: 3 (odd), Index 3: 5 (odd) -> sum = 0
    assert add([1, 3, 3, 5]) == 0

def test_even_indices_ignored():
    # Even elements are at even indices (0 and 2), odd index has odd elements
    assert add([2, 3, 4, 5]) == 0

def test_single_element():
    assert add([4]) == 0

def test_empty_list_edge_case():
    # Though prompt says non-empty, let's test length 2
    assert add([1, 2]) == 2
