import pytest
from solution import *


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_single_element():
    assert triples_sum_to_zero([1]) is False
    assert triples_sum_to_zero([0]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_exactly_three_elements():
    assert triples_sum_to_zero([1, 2, -3]) is True
    assert triples_sum_to_zero([-3, 2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_all_zeros():
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([0, 0, 0, 0]) is True


def test_only_one_zero():
    assert triples_sum_to_zero([0, 1, 2]) is False
    assert triples_sum_to_zero([0, 1, -1]) is True
    assert triples_sum_to_zero([0, 5, -5, 3]) is True


def test_distinct_indices_with_duplicate_values():
    # Uses the same computed value but at different indices
    assert triples_sum_to_zero([1, -1, 1, -1]) is True
    assert triples_sum_to_zero([1, 1, -2]) is True
    assert triples_sum_to_zero([-1, -1, 2]) is True
    assert triples_sum_to_zero([2, 2, 2]) is False


def test_repeated_value_needed_three_times():
    # Only two copies available -> cannot form a triple of identical values
    assert triples_sum_to_zero([0, 0]) is False
    assert triples_sum_to_zero([1, 1]) is False
    assert triples_sum_to_zero([5, 5, 5]) is False


def test_negatives_and_positives():
    assert triples_sum_to_zero([-5, 2, 3]) is True
    assert triples_sum_to_zero([-4, 1, 2]) is False
    assert triples_sum_to_zero([-1, -2, -3]) is False
    assert triples_sum_to_zero([-10, 4, 6]) is True


def test_triple_at_end_of_list():
    assert triples_sum_to_zero([1, 2, 3, 4, -10, 6]) is True


def test_no_zero_sum_pairs_plus_zero():
    assert triples_sum_to_zero([0, 1, 2, 4]) is False
    assert triples_sum_to_zero([0, -1, -2, -4]) is False


def test_larger_list():
    assert triples_sum_to_zero([10, 20, 30, 40, 50, -60, 70]) is True
    assert triples_sum_to_zero([10, 20, 30, 40, 50, 60, 70]) is False


def test_single_zero_with_large_list():
    assert triples_sum_to_zero([0, 100, -100, 5, 6, 7]) is True
    assert triples_sum_to_zero([0, 100, 200, 5, 6, 7]) is False


def test_positive_only_list():
    assert triples_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_negative_only_list():
    assert triples_sum_to_zero([-1, -2, -3, -4, -5]) is False
