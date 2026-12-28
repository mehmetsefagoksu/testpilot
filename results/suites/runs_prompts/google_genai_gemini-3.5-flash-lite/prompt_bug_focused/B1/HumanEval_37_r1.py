from solution import sort_even

def test_basic_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_empty():
    assert sort_even([]) == []

def test_single_element():
    assert sort_even([42]) == [42]

def test_two_elements():
    assert sort_even([4, 1]) == [4, 1]

def test_sorting_evens():
    assert sort_even([9, 2, 5, 4, 1, 6]) == [1, 2, 5, 4, 9, 6]

def test_more_evens_than_odds():
    assert sort_even([7, 2, 5]) == [5, 2, 7]

def test_negative_numbers():
    assert sort_even([-1, 2, -3, 4]) == [-3, 2, -1, 4]

def test_duplicates():
    assert sort_even([3, 1, 3, 2, 1]) == [1, 1, 3, 2, 3]
