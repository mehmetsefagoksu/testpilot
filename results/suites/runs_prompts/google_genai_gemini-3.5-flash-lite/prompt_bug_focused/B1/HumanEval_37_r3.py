from solution import sort_even

def test_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_empty():
    assert sort_even([]) == []

def test_single_element():
    assert sort_even([42]) == [42]

def test_two_elements():
    assert sort_even([10, 5]) == [10, 5]
    assert sort_even([5, 10]) == [5, 10]

def test_odd_length():
    assert sort_even([9, 2, 5, 4, 1]) == [1, 2, 5, 4, 9]

def test_even_length():
    assert sort_even([7, 2, 1, 4]) == [1, 2, 7, 4]

def test_duplicates():
    # evens: 4, 4, 1 -> sorted: 1, 4, 4
    # odds: 1, 2, 3
    # zip: (1,1), (4,2), (4,3) -> [1, 1, 4, 2, 4, 3]
    assert sort_even([4, 1, 4, 2, 1, 3]) == [1, 1, 4, 2, 4, 3]

def test_negative_numbers():
    assert sort_even([-1, 5, -3, 2, -2]) == [-3, 5, -2, 2, -1]
