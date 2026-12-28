from solution import triples_sum_to_zero


def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_three_elements():
    assert triples_sum_to_zero([1, 2, -3]) is True
    assert triples_sum_to_zero([-3, 1, 2]) is True
    assert triples_sum_to_zero([1, 2, -2]) is False
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([0, 0, 1]) is False


def test_zeroes():
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([0, 0, 5]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_duplicate_values_distinct_indices():
    # three equal zeroes at distinct positions must count
    assert triples_sum_to_zero([1, 0, 0, 0]) is True
    # two equal values cannot be used twice
    assert triples_sum_to_zero([5, 0, 0]) is False
    assert triples_sum_to_zero([-1, -1, 3]) is False
    assert triples_sum_to_zero([-1, -1, 2]) is True


def test_negatives_and_positives():
    assert triples_sum_to_zero([-5, 2, 3]) is True
    assert triples_sum_to_zero([-4, 1, 2]) is False
    assert triples_sum_to_zero([-3, -2, -1]) is False
    assert triples_sum_to_zero([1, 2, 3]) is False
    assert triples_sum_to_zero([-1, -2, 3, 4]) is True


def test_triple_at_the_end():
    assert triples_sum_to_zero([10, 20, 30, 40, -70]) is True


def test_triple_spread_across_list():
    assert triples_sum_to_zero([-100, 5, 8, 9, 100, 0]) is True  # -100 + 100 + 0
    assert triples_sum_to_zero([-1, 1, 2, 3]) is False


def test_all_same_positive():
    assert triples_sum_to_zero([4, 4, 4, 4]) is False


def test_no_triple_in_larger_list():
    assert triples_sum_to_zero([1, 2, 4, 8, 16, 32, 64]) is False


def test_returns_bool_type():
    assert isinstance(triples_sum_to_zero([1, 2, -3]), bool)
    assert isinstance(triples_sum_to_zero([1, 2, 3]), bool)
