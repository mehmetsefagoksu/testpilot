from solution import sort_even

def test_examples():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_empty_and_single():
    assert sort_even([]) == []
    assert sort_even([1]) == [1]

def test_longer_even_indices():
    # len(evens) > len(odds) case
    # [5, 2, 1, 4, 3] -> evens: [5, 1, 3] sorted -> [1, 3, 5], odds: [2, 4]
    # merged: [1, 2, 3, 4, 5]
    assert sort_even([5, 2, 1, 4, 3]) == [1, 2, 3, 4, 5]
