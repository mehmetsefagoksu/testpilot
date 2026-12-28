from solution import *


def test_doctest_false_1():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_doctest_true_1():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_doctest_false_2():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_doctest_true_2():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_doctest_single():
    assert triples_sum_to_zero([1]) is False


def test_empty():
    assert triples_sum_to_zero([]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False


def test_exactly_three_zero():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_exactly_three_no_zero():
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_three_positive():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_need_distinct_indices():
    # only two zeros, so no triple summing to zero
    assert triples_sum_to_zero([0, 0]) is False


def test_duplicates_forming_zero():
    assert triples_sum_to_zero([1, 1, -2]) is True


def test_triple_at_end():
    assert triples_sum_to_zero([10, 20, 30, -1, -2, 3]) is True


def test_all_negative():
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_mixed_large():
    assert triples_sum_to_zero([5, -5, 7, 100, -200]) is False


def test_zeros_with_positives():
    assert triples_sum_to_zero([0, 0, 1, -1]) is True


def test_pair_only_sums_zero():
    assert triples_sum_to_zero([-4, 4, 9]) is False
