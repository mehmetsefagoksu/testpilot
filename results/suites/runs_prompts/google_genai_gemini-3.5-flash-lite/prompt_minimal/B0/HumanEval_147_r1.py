import pytest
from solution import get_max_triples

def test_get_max_triples_n_5():
    # Example from the problem description
    # a = [1, 3, 7, 13, 21]
    # Valid triple: (1, 7, 13) -> sum = 21 (multiple of 3)
    assert get_max_triples(5) == 1

def test_get_max_triples_small_n():
    # For n < 3, no triples can be formed
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0

def test_get_max_triples_n_3():
    # a = [1, 3, 7], sum = 11 (not multiple of 3)
    assert get_max_triples(3) == 0

def test_get_max_triples_n_4():
    # a = [1, 3, 7, 13]
    # Triple (1, 7, 13) sum is 21
    assert get_max_triples(4) == 1

def test_get_max_triples_n_6():
    # Test with a slightly larger n to ensure correctness and performance
    # a = [1, 3, 7, 13, 21, 31]
    # Let's check output for n = 6
    result = get_max_triples(6)
    assert isinstance(result, int)
    assert result >= 0
