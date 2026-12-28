from solution import pairs_sum_to_zero


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element():
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([1]) is False
    assert pairs_sum_to_zero([-1]) is False


def test_two_elements_sum_to_zero():
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([-5, 5]) is True


def test_two_elements_do_not_sum_to_zero():
    assert pairs_sum_to_zero([1, 1]) is False
    assert pairs_sum_to_zero([-2, -3]) is False


def test_multiple_elements_no_pair():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_multiple_elements_with_pair():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_duplicate_zeros():
    # Two separate zeros at different indices should sum to 0
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([1, 2, 0, 3, 0]) is True


def test_same_value_not_distinct_indices():
    # A single element cannot be paired with itself to sum to zero unless another exists
    assert pairs_sum_to_zero([0]) is False
    assert pairs_sum_to_zero([5]) is False
