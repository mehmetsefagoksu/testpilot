from solution import pairs_sum_to_zero


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element():
    assert pairs_sum_to_zero([1]) is False
    assert pairs_sum_to_zero([0]) is False


def test_two_elements_sum_to_zero():
    assert pairs_sum_to_zero([5, -5]) is True


def test_two_elements_do_not_sum_to_zero():
    assert pairs_sum_to_zero([5, 5]) is False
    assert pairs_sum_to_zero([0, 1]) is False


def test_multiple_elements_no_pair():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_multiple_elements_with_pair():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_multiple_zeros():
    # Two distinct elements that are both zero should sum to zero (0 + 0 == 0)
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([1, 0, 0, 2]) is True


def test_same_element_not_distinct_indices():
    # A single zero in the list cannot pair with itself because indices must be distinct
    assert pairs_sum_to_zero([0]) is False


def test_boundary_index_checks():
    # Test pairs at the very beginning and very end of the list
    assert pairs_sum_to_zero([-10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) is True
    # Test when the summing pair is at the last two positions
    assert pairs_sum_to_zero([1, 2, 3, -5, 5]) is True
