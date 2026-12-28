from solution import triples_sum_to_zero


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_single_element():
    assert triples_sum_to_zero([1]) is False


def test_two_elements():
    assert triples_sum_to_zero([1, -1]) is False


def test_three_elements_no_sum_to_zero():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_three_elements_sum_to_zero():
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_docstring_example_1():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_docstring_example_2():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_docstring_example_3():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_docstring_example_4():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_docstring_example_5():
    assert triples_sum_to_zero([1]) is False


def test_zeros_with_other_elements():
    assert triples_sum_to_zero([0, 0, 0, 1]) is True
    assert triples_sum_to_zero([0, 0, 1, 2]) is False


def test_negative_numbers():
    assert triples_sum_to_zero([-1, -2, -3]) is False
    assert triples_sum_to_zero([-1, 2, -1]) is True
