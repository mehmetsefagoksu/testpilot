from solution import sort_even

def test_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_empty_and_single():
    assert sort_even([]) == []
    assert sort_even([1]) == [1]

def test_even_longer_than_odd():
    # len(evens) > len(odds), e.g. [5, 2, 3] -> evens [5, 3], odds [2] -> sorted evens [3, 5] -> [3, 2, 5]
    assert sort_even([5, 2, 3]) == [3, 2, 5]
