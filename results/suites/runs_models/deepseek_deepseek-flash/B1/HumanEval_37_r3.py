from solution import sort_even


def test_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_empty():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([7]) == [7]


def test_two_elements_unchanged():
    assert sort_even([4, 9]) == [4, 9]
    assert sort_even([9, 4]) == [9, 4]


def test_even_length():
    assert sort_even([4, 1, 2, 2]) == [2, 1, 4, 2]
    assert sort_even([3, 5, 1, 6]) == [1, 5, 3, 6]
    assert sort_even([2, 1]) == [2, 1]


def test_odd_length():
    assert sort_even([4, 1, 2]) == [2, 1, 4]
    assert sort_even([9, 8, 7, 6, 5]) == [5, 8, 7, 6, 9]
    assert sort_even([5, 6, 3]) == [3, 6, 5]


def test_negatives_and_duplicates():
    assert sort_even([-1, 0, -5, 3, 2]) == [-5, 0, -1, 3, 2]
    assert sort_even([3, 1, 3]) == [3, 1, 3]


def test_all_zeros():
    assert sort_even([0, 0, 0, 0]) == [0, 0, 0, 0]


def test_input_not_mutated():
    original = [5, 6, 3, 4]
    result = sort_even(original)
    assert result == [3, 6, 5, 4]
    assert original == [5, 6, 3, 4]


def test_odds_positions_preserved():
    data = [10, 1, 30, 2, 20, 3]
    out = sort_even(data)
    assert out[1] == 1
    assert out[3] == 2
    assert out[5] == 3
    assert out == [10, 1, 20, 2, 30, 3]


def test_longer_list_odd_length():
    assert sort_even([9, 8, 7, 6, 5, 4, 3]) == [3, 8, 5, 6, 7, 4, 9]
