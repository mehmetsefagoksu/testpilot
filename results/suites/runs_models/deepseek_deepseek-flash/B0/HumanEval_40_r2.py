from solution import *


def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_empty_and_small_lists():
    assert triples_sum_to_zero([]) is False
    assert triples_sum_to_zero([0]) is False
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_exactly_three_elements():
    assert triples_sum_to_zero([1, 2, -3]) is True
    assert triples_sum_to_zero([1, 2, -2]) is False
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([-1, -2, 3]) is True


def test_no_triple_sums_to_zero():
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([5, 5, 5]) is False
    assert triples_sum_to_zero([-1, -2, -3]) is False
    assert triples_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_all_zeros():
    assert triples_sum_to_zero([0, 0, 0, 0]) is True
    assert triples_sum_to_zero([0, 1, 2]) is False


def test_duplicates_require_distinct_positions():
    # Two -1s and a 2: uses distinct indices, should be True.
    assert triples_sum_to_zero([-1, -1, 2]) is True
    # Single -1 cannot be reused.
    assert triples_sum_to_zero([-1, 2]) is False
    # Only one 0 and two 0s missing.
    assert triples_sum_to_zero([0, 1, -1]) is True


def test_triple_found_later_in_list():
    assert triples_sum_to_zero([10, 20, 30, -50, 1]) is True
    assert triples_sum_to_zero([1, 1, 1, 1, -1, 1]) is False


def test_negative_and_positive_mixed():
    assert triples_sum_to_zero([-5, 2, 3]) is True
    assert triples_sum_to_zero([-5, 2, 4]) is False
    assert triples_sum_to_zero([100, -100, 0]) is True


def test_long_list_without_zero_triple():
    assert triples_sum_to_zero(list(range(1, 20))) is False
    assert triples_sum_to_zero([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) is False
