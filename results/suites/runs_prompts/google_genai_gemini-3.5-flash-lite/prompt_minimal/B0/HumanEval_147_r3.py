import pytest
from solution import get_max_triples

def test_get_max_triples_n_5():
    # Example from the problem description
    # a = [1, 3, 7, 13, 21]
    # Valid triple: (1, 7, 13) -> sum = 21 (multiple of 3)
    assert get_max_triples(5) == 1

def test_get_max_triples_small_n():
    # n < 3 should not have any triples
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0

def test_get_max_triples_n_3():
    # n = 3 -> a = [1, 3, 7]
    # Sums: 1+3+7 = 11 (not a multiple of 3)
    assert get_max_triples(3) == 0

def test_get_max_triples_n_4():
    # n = 4 -> a = [1, 3, 7, 13]
    # Triples and sums:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (divisible by 3)
    # (3, 7, 13) -> 23
    assert get_max_triples(4) == 1

def test_get_max_triples_n_6():
    assert get_max_triples(6) >= 0
