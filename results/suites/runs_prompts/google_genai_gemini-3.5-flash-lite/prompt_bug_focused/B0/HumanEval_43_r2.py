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
    assert pairs_sum_to_zero([0, 0]) is True


def test_two_elements_do_not_sum_to_zero():
    assert pairs_sum_to_zero([1, 1]) is False
    assert pairs_sum_to_zero([1, 2]) is False
    assert pairs_sum_to_zero([-1, -2]) is False


def test_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False


def test_multiple_elements_no_pair():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False
    assert pairs_sum_to_zero([-3, -2, -1, 4]) is False


def test_multiple_elements_with_pair():
    assert pairs_sum_to_zero([10, -10, 20, 30]) is True
    assert pairs_sum_to_zero([1, 2, -1, 3]) is True
    assert pairs_sum_to_zero([0, 1, 2, -1]) is True


def test_distinct_indices_same_value():
    # If the list has multiple zeros or duplicate numbers at different indices,
    # distinct elements means distinct indices according to the implementation `range(i + 1, len(l))`.
    # E.g., [0, 0] should return True because they are at index 0 and 1.
    assert pairs_sum_to_zero([0, 0]) is True
    # What about [-2, 1, 1, 2]? Index 0 (-2) and index 3 (2) sum to 0.
    assert pairs_sum_to_zero([-2, 1, 1, 2]) is True
