from solution import pairs_sum_to_zero


def test_pairs_sum_to_zero_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_empty_list():
    assert pairs_sum_to_zero([]) is False


def test_single_element_zero():
    # A single zero cannot form a pair with a *distinct* element
    assert pairs_sum_to_zero([0]) is False


def test_two_elements_sum_to_zero():
    assert pairs_sum_to_zero([-5, 5]) is True
    assert pairs_sum_to_zero([5, -5]) is True


def test_two_elements_do_not_sum_to_zero():
    assert pairs_sum_to_zero([5, 5]) is False
    assert pairs_sum_to_zero([0, 1]) is False


def test_multiple_zeros():
    # Two zeros at different indices sum to zero (0 + 0 == 0)
    assert pairs_sum_to_zero([0, 0]) is True


def test_mixed_elements_true():
    assert pairs_sum_to_zero([-10, 2, 3, 10]) is True
    assert pairs_sum_to_zero([1, -1, 2, 3]) is True


def test_mixed_elements_false():
    assert pairs_sum_to_zero([-10, 2, 3, 11]) is False
    assert pairs_sum_to_zero([10, 20, 30]) is False
