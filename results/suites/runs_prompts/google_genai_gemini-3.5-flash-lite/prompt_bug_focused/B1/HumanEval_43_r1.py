from solution import pairs_sum_to_zero

def test_docstring_examples():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True
    assert pairs_sum_to_zero([1]) is False

def test_empty_list():
    assert pairs_sum_to_zero([]) is False

def test_two_elements_sum_to_zero():
    assert pairs_sum_to_zero([-1, 1]) is True
    assert pairs_sum_to_zero([1, -1]) is True
    assert pairs_sum_to_zero([0, 0]) is True

def test_two_elements_no_sum_to_zero():
    assert pairs_sum_to_zero([1, 2]) is False
    assert pairs_sum_to_zero([-1, -2]) is False

def test_multiple_elements_true():
    assert pairs_sum_to_zero([3, -3, 5]) is True
    assert pairs_sum_to_zero([0, 1, -1]) is True

def test_multiple_elements_false():
    assert pairs_sum_to_zero([1, 2, 3, 4]) is False
    assert pairs_sum_to_zero([-1, -2, -3]) is False
