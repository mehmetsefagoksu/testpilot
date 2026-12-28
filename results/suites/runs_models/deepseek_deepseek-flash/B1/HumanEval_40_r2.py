from solution import *


def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_one_element():
    assert triples_sum_to_zero([0]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_three_elements():
    assert triples_sum_to_zero([1, 2, -3]) is True
    assert triples_sum_to_zero([1, 2, 4]) is False
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([0, 0, 1]) is False


def test_distinct_elements_required():
    # same position cannot be used twice
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([5, -5]) is False
    assert triples_sum_to_zero([0, 1]) is False


def test_zero_triples():
    assert triples_sum_to_zero([0, 0, 0, 1]) is True
    assert triples_sum_to_zero([0, 0, 1]) is False
    assert triples_sum_to_zero([0]) is False


def test_duplicate_values_allowed():
    assert triples_sum_to_zero([2, 2, -4]) is True
    assert triples_sum_to_zero([-2, -2, 4]) is True
    assert triples_sum_to_zero([2, 2, 2]) is False


def test_negative_and_positive_mix():
    assert triples_sum_to_zero([-1, -1, 2]) is True
    assert triples_sum_to_zero([-5, 2, 3]) is True
    assert triples_sum_to_zero([-5, 2, 2]) is False


def test_triple_at_end_of_list():
    assert triples_sum_to_zero([10, 11, 12, 1, 2, -3]) is True
    assert triples_sum_to_zero([1, 2, -3, 10, 11, 12]) is True


def test_no_zero_sum_with_larger_lists():
    assert triples_sum_to_zero([1, 2, 4, 8, 16]) is False
    assert triples_sum_to_zero([5, 6, 7]) is False
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_single_zero_and_two_equal_negatives():
    assert triples_sum_to_zero([0, 5, -5]) is True
    assert triples_sum_to_zero([5, -5, 0, 1, 2]) is True


def test_returns_bool_type():
    assert isinstance(triples_sum_to_zero([1, 3, -2, 1]), bool)
    assert isinstance(triples_sum_to_zero([1, 2, 3, 7]), bool)
