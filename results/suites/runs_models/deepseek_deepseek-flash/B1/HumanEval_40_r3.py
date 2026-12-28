from solution import *


def test_docstring_examples():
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


def test_three_elements():
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([1, -1, 0]) is True
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_distinct_elements_required():
    # only one 0 present, so cannot pick three distinct elements summing to zero
    assert triples_sum_to_zero([0, 1]) is False
    # requires reusing the same index twice -> False
    assert triples_sum_to_zero([5, -3]) is False
    assert triples_sum_to_zero([1, 1]) is False


def test_repeated_values_but_distinct_indices():
    # two -1s and one 2 at distinct indices
    assert triples_sum_to_zero([2, -1, -1]) is True
    assert triples_sum_to_zero([-1, -1, 2]) is True


def test_all_zeros():
    assert triples_sum_to_zero([0, 0, 0, 0]) is True


def test_all_same_positive():
    assert triples_sum_to_zero([1, 1, 1]) is False
    assert triples_sum_to_zero([7, 7, 7, 7]) is False


def test_all_same_negative():
    assert triples_sum_to_zero([-1, -1, -1]) is False
    assert triples_sum_to_zero([-2, -2, -2, -2]) is False


def test_zero_triple_with_zeros_and_opposites():
    assert triples_sum_to_zero([0, 5, -5]) is True
    assert triples_sum_to_zero([5, 0, -5]) is True
    assert triples_sum_to_zero([-5, 5, 0]) is True


def test_pair_at_end_only():
    assert triples_sum_to_zero([100, 200, 300, 4, -1, -3]) is True


def test_no_sum_zero_large_positive():
    assert triples_sum_to_zero([1, 2, 4, 8, 16, 32]) is False


def test_no_sum_zero_large_negative():
    assert triples_sum_to_zero([-1, -2, -4, -8, -16]) is False


def test_mixed_no_triple():
    assert triples_sum_to_zero([1, 2, 3, 4, 5, 6]) is False
    assert triples_sum_to_zero([-1, 0, 1, 2]) is True
    assert triples_sum_to_zero([-1, 1, 2, 3]) is False


def test_triple_found_late_in_list():
    assert triples_sum_to_zero([10, 20, 30, 40, 50, -60, -40]) is True


def test_negative_and_positive_mixed():
    assert triples_sum_to_zero([-3, 1, 2]) is True
    assert triples_sum_to_zero([-3, 1, 1]) is False


def test_result_is_boolean_type():
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_long_list_no_triple():
    assert triples_sum_to_zero(list(range(1, 50))) is False


def test_long_list_with_triple_at_end():
    lst = list(range(1, 20)) + [-5, -14, 1]
    assert triples_sum_to_zero(lst) is True
