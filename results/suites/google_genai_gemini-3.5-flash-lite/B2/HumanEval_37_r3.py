from solution import sort_even

def test_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_even_longer_than_odd():
    assert sort_even([5, 2, 1]) == [1, 2, 5]

def test_empty_and_single():
    assert sort_even([]) == []
    assert sort_even([42]) == [42]

def test_sorting_behavior():
    assert sort_even([7, 1, 5, 3, 9, 2]) == [5, 1, 7, 3, 9, 2]
