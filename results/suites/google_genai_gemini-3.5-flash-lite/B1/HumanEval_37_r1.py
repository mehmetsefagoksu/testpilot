from solution import sort_even

def test_sort_even_basic():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_sort_even_empty():
    assert sort_even([]) == []

def test_sort_even_single():
    assert sort_even([1]) == [1]

def test_sort_even_two_elements():
    assert sort_even([2, 1]) == [2, 1]

def test_sort_even_more_evens_than_odds():
    assert sort_even([4, 2, 1, 3, 5]) == [1, 2, 4, 3, 5]

def test_sort_even_negative_numbers():
    assert sort_even([-1, 5, -3, 2, 0]) == [-3, 5, -1, 2, 0]
