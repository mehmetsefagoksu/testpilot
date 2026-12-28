from solution import add


def test_example():
    assert add([4, 2, 6, 7]) == 2


def test_single_element():
    assert add([5]) == 0
    assert add([4]) == 0


def test_only_even_at_odd_indices():
    assert add([1, 2, 3, 4, 5]) == 6


def test_no_even_at_odd_indices():
    assert add([1, 3, 5, 7]) == 0


def test_negatives():
    assert add([1, -2, 3, -4]) == -6
    assert add([1, -3, 2, -5]) == 0


def test_zeros():
    assert add([1, 0, 1, 0]) == 0


def test_two_elements():
    assert add([1, 2]) == 2
    assert add([1, 3]) == 0


def test_longer_list():
    assert add([10, 20, 30, 40, 50, 60, 70]) == 120


def test_even_value_at_odd_index_last_position():
    assert add([1, 2, 3, 4, 5, 100]) == 106


def test_all_even():
    assert add([2, 4, 6, 8, 10]) == 12


def test_even_index_values_ignored():
    assert add([2, 1, 4, 3]) == 0
