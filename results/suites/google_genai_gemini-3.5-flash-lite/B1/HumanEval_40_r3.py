from solution import triples_sum_to_zero

def test_docstring_examples():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([1, 2, 3, 7]) is False
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True
    assert triples_sum_to_zero([1]) is False

def test_short_lists():
    assert triples_sum_to_zero([]) is False
    assert triples_sum_to_zero([0]) is False
    assert triples_sum_to_zero([1, -1]) is False

def test_three_elements():
    assert triples_sum_to_zero([0, 0, 0]) is True
    assert triples_sum_to_zero([1, 2, -3]) is True
    assert triples_sum_to_zero([1, 2, 3]) is False

def test_duplicate_elements_distinct_indices():
    assert triples_sum_to_zero([0, 0, 0, 5]) is True
    assert triples_sum_to_zero([1, -1, 0]) is True
