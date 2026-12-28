import pytest
from solution import triples_sum_to_zero


def test_triples_sum_to_zero_false_cases():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([1]) is False
    assert triples_sum_to_zero([1, 2]) is False
    assert triples_sum_to_zero([]) is False


def test_triples_sum_to_zero_true_cases():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([-1, 0, 1]) is True


def test_triples_sum_to_zero_with_duplicates():
    # Distinct elements based on indices, even if values repeat
    assert triples_sum_to_zero([0, 0, 0, 1]) is True
    assert triples_sum_to_zero([1, -1, 0, 1]) is True
