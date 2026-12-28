from solution import *


def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_one_and_two_elements():
    assert triples_sum_to_zero([0]) is False
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_exact_three_elements():
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([1, -1, 0]) is True
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_negatives_only():
    assert triples_sum_to_zero([-1, -2, -3, -10]) is False


def test_positives_only():
    assert triples_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_zeros_stack():
    assert triples_sum_to_zero([0, 1, 2, 3]) is False
    assert triples_sum_to_zero([0, 0, 1, 2]) is False
    assert triples_sum_to_zero([0, 0, 0, 5]) is True


def test_triple_at_the_end():
    assert triples_sum_to_zero([10, 20, 30, 1, 2, -3]) is True


def test_triple_at_the_start():
    assert triples_sum_to_zero([-5, 2, 3, 100, 200]) is True


def test_uses_distinct_elements():
    # Only one -1: can't pick it twice, and (-1, -1, 2) isn't possible
    assert triples_sum_to_zero([-1, 2, 5, 7]) is False
    # Two zeros and one zero would need a third zero
    assert triples_sum_to_zero([0, 0, 1]) is False
    # A repeated element can be used in a triple because positions are distinct
    assert triples_sum_to_zero([1, -1, 0]) is True
    assert triples_sum_to_zero([-1, -1, 2]) is True
    assert triples_sum_to_zero([-2, 1, 1]) is True


def test_duplicates_needed_at_different_positions():
    # Two -1s present so (-1, -1, 2) works, but not across different values
    assert triples_sum_to_zero([1, 2, 3, 4]) is False
    assert triples_sum_to_zero([-1, -1, 5, 6]) is False
    assert triples_sum_to_zero([-1, -1, 2, 10]) is True


def test_larger_lists():
    assert triples_sum_to_zero(list(range(1, 101))) is False
    assert triples_sum_to_zero(list(range(-50, 51))) is True


def test_large_values():
    assert triples_sum_to_zero([10**9, -10**9, 0]) is True
    assert triples_sum_to_zero([10**9, 10**9, -10**9]) is False
    assert triples_sum_to_zero([2 * 10**9, -10**9, -10**9]) is True
