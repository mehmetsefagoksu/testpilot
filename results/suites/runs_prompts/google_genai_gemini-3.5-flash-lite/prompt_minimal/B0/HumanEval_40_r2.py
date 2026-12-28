import pytest
from solution import triples_sum_to_zero


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_single_element():
    assert triples_sum_to_zero([1]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False


def test_no_triples_sum_to_zero():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_triples_sum_to_zero_basic():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_exact_sum_zero():
    assert triples_sum_to_zero([-1, 0, 1]) is True


def test_duplicates_handling():
    # The problem asks for three distinct elements (indices), not necessarily distinct values.
    # [0, 0, 0] has indices (0, 1, 2) whose values sum to 0.
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([1, -1, 0, 0]) is True
