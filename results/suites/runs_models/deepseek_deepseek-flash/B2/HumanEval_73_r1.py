from solution import smallest_change


def test_docstring_examples():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_empty_and_single():
    assert smallest_change([]) == 0
    assert smallest_change([7]) == 0
    assert smallest_change([-3]) == 0


def test_two_elements():
    assert smallest_change([1, 1]) == 0
    assert smallest_change([1, 2]) == 1
    assert smallest_change([0, -1]) == 1


def test_all_mismatched():
    assert smallest_change([1, 2, 3, 4]) == 2
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_all_equal():
    assert smallest_change([5, 5, 5, 5]) == 0
    assert smallest_change([0, 0, 0, 0, 0, 0, 0]) == 0


def test_negatives_and_zeros():
    assert smallest_change([-1, 0, -1]) == 0
    assert smallest_change([-1, 0, 1]) == 1
    assert smallest_change([0, 0, -0]) == 0


def test_odd_length_middle_ignored():
    assert smallest_change([1, 2, 99, 2, 1]) == 0
    assert smallest_change([1, 2, 99, 3, 1]) == 1


def test_large_values():
    assert smallest_change([10**9, -10**9]) == 1
    assert smallest_change([10**9, -10**9, 10**9]) == 0
