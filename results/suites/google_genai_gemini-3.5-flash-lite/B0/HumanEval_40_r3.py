from solution import triples_sum_to_zero


def test_empty_list():
    assert triples_sum_to_zero([]) is False


def test_list_with_fewer_than_three_elements():
    assert triples_sum_to_zero([1]) is False
    assert triples_sum_to_zero([1, -1]) is False


def test_no_triplets_summing_to_zero():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_triplets_summing_to_zero_basic():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_zero_triplets():
    # Three zeros forming a sum of zero
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_mixed_signs_and_duplicates():
    assert triples_sum_to_zero([-1, 0, 1, 2, -1]) is True
    assert triples_sum_to_zero([-5, 2, 3, 0]) is True


def test_exact_three_elements():
    assert triples_sum_to_zero([1, 2, -3]) is True
    assert triples_sum_to_zero([1, 2, 3]) is False
