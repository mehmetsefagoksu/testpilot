from solution import sort_even

def test_sort_even_basic():
    assert sort_even([1, 2, 3]) == [1, 2, 3]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_sort_even_empty():
    assert sort_even([]) == []

def test_sort_even_single():
    assert sort_even([42]) == [42]

def test_sort_even_two_elements():
    # evens are index 0 ([10]), odds are index 1 ([5])
    # evens sorted is [10], zipped with odds [5] -> zip([10], [5]) -> (10, 5) -> [10, 5]
    assert sort_even([10, 5]) == [10, 5]

def test_sort_even_longer():
    assert sort_even([7, 1, 4, 3, 2, 5]) == [2, 1, 4, 3, 7, 5]
    assert sort_even([7, 1, 4, 3, 2]) == [2, 1, 4, 3, 7]
