from solution import pairs_sum_to_zero


def test_no_pairs_sum_to_zero_basic():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_no_pairs_sum_to_zero_mixed_signs():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_no_pairs_sum_to_zero_all_positive():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_pairs_sum_to_zero_positive_and_negative():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_single_element_list():
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_two_elements_sum_to_zero():
    assert pairs_sum_to_zero([-5, 5]) is True


def test_two_elements_do_not_sum_to_zero():
    assert pairs_sum_to_zero([-5, 4]) is False


def test_multiple_zeros():
    assert pairs_sum_to_zero([0, 0]) is True


def test_single_zero_with_other_numbers():
    assert pairs_sum_to_zero([0, 1, 2]) is False


def test_duplicate_non_zero_numbers_no_zero_sum():
    assert pairs_sum_to_zero([3, 3, 5]) is False
