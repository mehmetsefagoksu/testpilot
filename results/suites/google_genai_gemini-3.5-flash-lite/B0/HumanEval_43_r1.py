from solution import pairs_sum_to_zero


def test_no_pairs_sum_to_zero():
    """Test lists that do not contain any pair summing to zero."""
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_pairs_sum_to_zero_true():
    """Test lists that contain at least one pair summing to zero."""
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([0, 0]) is True
    assert pairs_sum_to_zero([5, -5, 2]) is True


def test_edge_cases():
    """Test edge cases such as empty lists or single-element lists."""
    assert pairs_sum_to_zero([]) is False
    assert pairs_sum_to_zero([1]) is False
    assert pairs_sum_to_zero([0]) is False


def test_multiple_zeros():
    """Test lists with multiple zeros to ensure distinct elements are used."""
    # A single zero at index i and another at index j will sum to 0.
    assert pairs_sum_to_zero([0, 0, 1]) is True
