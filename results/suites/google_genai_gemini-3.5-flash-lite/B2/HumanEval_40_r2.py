from solution import triples_sum_to_zero

def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False

def test_empty_and_short_lists():
    assert triples_sum_to_zero([]) is False
    assert triples_sum_to_zero([0, 0]) is False
    assert triples_sum_to_zero([0, 0, 0]) is True

def test_negative_numbers():
    assert triples_sum_to_zero([-1, -2, 3]) is True
    assert triples_sum_to_zero([-5, 2, 3]) is True
