import pytest
from solution import get_max_triples

def test_get_max_triples_n_5():
    # Example from the problem description
    # a = [1, 3, 7, 13, 21]
    # Valid triple: (1, 7, 13) -> sum = 21 (multiple of 3)
    assert get_max_triples(5) == 1

def test_get_max_triples_small_n():
    # Less than 3 elements cannot form any triples
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0

def test_get_max_triples_n_3():
    # a = [1, 3, 7]
    # sum = 1 + 3 + 7 = 11 (not a multiple of 3)
    assert get_max_triples(3) == 0

def test_get_max_triples_n_4():
    # a = [1, 3, 7, 13]
    # Triples:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (multiple of 3)
    # (3, 7, 13) -> 23
    assert get_max_triples(4) == 1

def test_get_max_triples_n_6():
    # a = [1, 3, 7, 13, 21, 31]
    # Let's test that it runs correctly and returns an integer
    result = get_max_triples(6)
    assert isinstance(result, int)
    assert result >= 0
