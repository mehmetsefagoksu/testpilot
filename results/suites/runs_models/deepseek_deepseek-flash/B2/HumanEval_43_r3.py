from solution import pairs_sum_to_zero


def test_doctest_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element_variants():
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([-7]) is False


def test_two_elements():
    assert pairs_sum_to_zero([5, -5]) is True
    assert pairs_sum_to_zero([-5, 5]) is True
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([1, 2]) is False
    assert pairs_sum_to_zero([-1, -1]) is False


def test_pair_found_at_start():
    assert pairs_sum_to_zero([3, -3, 4, 8, 9]) is True


def test_pair_found_at_end():
    assert pairs_sum_to_zero([9, 4, 8, 1, -1]) is True


def test_requires_distinct_indices():
    # a single 0 is not enough; needs two zeros at different positions
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False
    assert pairs_sum_to_zero([0, 5, 0]) is True


def test_duplicates_that_do_not_sum_to_zero():
    assert pairs_sum_to_zero([2, 2, 2, 2]) is False
    assert pairs_sum_to_zero([-3, -3, -3]) is False


def test_larger_list_with_negatives():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, -3]) is True
    assert pairs_sum_to_zero([10, 20, 30, -10, 40]) is True
    assert pairs_sum_to_zero([1, 2, 3, 4, 5, 6]) is False


def test_positive_and_negative_small():
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([1, -1]) is True


def test_all_positive():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_all_negative():
    assert pairs_sum_to_zero([-1, -2, -3, -4]) is False
