from solution import triples_sum_to_zero


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_single_element():
    assert triples_sum_to_zero([0]) is False
    assert triples_sum_to_zero([5]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False
    assert triples_sum_to_zero([0, 0]) is False


def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False


def test_three_elements_sum_to_zero():
    assert triples_sum_to_zero([-1, 0, 1]) is True
    assert triples_sum_to_zero([5, -3, -2]) is True


def test_three_elements_do_not_sum_to_zero():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_duplicates_handling():
    # Distinct elements means distinct indices, so duplicate values at different indices can sum to zero
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([1, -1, 0, 0]) is True
    assert triples_sum_to_zero([1, 1, -2]) is True


def test_negative_numbers():
    assert triples_sum_to_zero([-5, -2, -3, 10]) is True
    assert triples_sum_to_zero([-1, -2, -3]) is False
