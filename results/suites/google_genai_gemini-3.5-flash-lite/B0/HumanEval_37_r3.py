from solution import sort_even


def test_empty_list():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([5]) == [5]


def test_two_elements():
    assert sort_even([4, 1]) == [4, 1]
    assert sort_even([2, 1]) == [2, 1]


def test_docstring_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_even_length_list():
    # evens at indices 0, 2, 4: [9, 1, 5] -> sorted: [1, 5, 9]
    # odds at indices 1, 3, 5: [2, 8, 4] -> unchanged: [2, 8, 4]
    # zipped: (1, 2), (5, 8), (9, 4) -> [1, 2, 5, 8, 9, 4]
    assert sort_even([9, 2, 1, 8, 5, 4]) == [1, 2, 5, 8, 9, 4]


def test_odd_length_list_more_evens():
    # evens at 0, 2, 4, 6: [7, 3, 9, 1] -> sorted: [1, 3, 7, 9]
    # odds at 1, 3, 5: [6, 4, 2] -> unchanged
    assert sort_even([7, 6, 3, 4, 9, 2, 1]) == [1, 6, 3, 4, 7, 2, 9]


def test_with_negatives_and_duplicates():
    assert sort_even([-1, 5, -3, 2, 0, 1]) == [-3, 5, -1, 2, 0, 1]
