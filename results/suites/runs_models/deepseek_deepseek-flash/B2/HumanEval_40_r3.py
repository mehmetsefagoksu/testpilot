from solution import *


def test_doctest_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_two_elements():
    assert triples_sum_to_zero([0, 0]) is False
    assert triples_sum_to_zero([1, -1]) is False


def test_three_elements_sum_zero():
    assert triples_sum_to_zero([1, 1, -2]) is True
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([-5, 2, 3]) is True


def test_three_elements_not_zero():
    assert triples_sum_to_zero([1, 1, 1]) is False
    assert triples_sum_to_zero([-1, -1, -1]) is False
    assert triples_sum_to_zero([0, 0, 1]) is False


def test_large_negative_and_positive():
    assert triples_sum_to_zero([1000000, -1000000, 0]) is True
    assert triples_sum_to_zero([-1000000, 500000, 499999]) is False


def test_all_zeros():
    assert triples_sum_to_zero([0, 0, 0, 0]) is True


def test_zero_not_enough():
    assert triples_sum_to_zero([0, 1, 2]) is False
    assert triples_sum_to_zero([0, 5]) is False
    assert triples_sum_to_zero([0]) is False


def test_distinct_positions_required():
    # Needs three distinct indices; only two elements.
    assert triples_sum_to_zero([0, 0]) is False
    # A single zero plus a pair summing to zero works, but 0 + 0 with one element does not.
    assert triples_sum_to_zero([0, 1, -1]) is True


def test_match_at_end_of_list():
    assert triples_sum_to_zero([10, 20, 30, 40, -70]) is True
    assert triples_sum_to_zero([10, 20, 30, 40]) is False


def test_match_involving_duplicates_sum():
    assert triples_sum_to_zero([5, 5, -10]) is True
    assert triples_sum_to_zero([5, 5, 5, -10]) is True
    assert triples_sum_to_zero([5]) is False
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([1, 2, 4]) is False
