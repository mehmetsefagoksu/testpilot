from solution import triples_sum_to_zero


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_single_element():
    assert triples_sum_to_zero([1]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False


def test_three_elements_sum_to_zero():
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_three_elements_do_not_sum_to_zero():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_four_elements_false():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_four_elements_true():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_longer_list_false():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_longer_list_true():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_zeros_triplet():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_zeros_with_others():
    assert triples_sum_to_zero([0, 0, 1, 2]) is False
