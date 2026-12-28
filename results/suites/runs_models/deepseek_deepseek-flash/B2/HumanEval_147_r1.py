import pytest

from solution import *


def test_example_n5():
    # a = [1, 3, 7, 13, 21]; only valid triple is (1, 7, 13)
    assert get_max_triples(5) == 1


def test_n1_no_triples():
    assert get_max_triples(1) == 0


def test_n2_no_triples():
    assert get_max_triples(2) == 0


def test_n3_no_triples():
    assert get_max_triples(3) == 0


def test_n4_single_triple():
    # a = [1, 3, 7, 13]; only (1, 7, 13) sums to 21, a multiple of 3
    assert get_max_triples(4) == 1


def test_n6():
    assert get_max_triples(6) == 4


def test_n7():
    assert get_max_triples(7) == 10


def test_n8():
    assert get_max_triples(8) == 11


def test_n9():
    assert get_max_triples(9) == 21


def test_n10():
    assert get_max_triples(10) == 36


def test_n11():
    assert get_max_triples(11) == 39


def test_n12():
    assert get_max_triples(12) == 60


def test_monotonic_increasing():
    prev = 0
    for n in range(1, 13):
        cur = get_max_triples(n)
        assert cur >= prev
        prev = cur


def test_upper_bound_by_combination_count():
    for n in range(1, 13):
        assert get_max_triples(n) <= n * (n - 1) * (n - 2) // 6


def test_zero_input():
    # range(1, n+1) is empty for n <= 0, so no triples exist
    assert get_max_triples(0) == 0
