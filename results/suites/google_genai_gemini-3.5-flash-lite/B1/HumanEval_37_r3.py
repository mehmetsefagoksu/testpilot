from solution import sort_even

def test_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]

def test_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]

def test_empty_list():
    assert sort_even([]) == []

def test_single_element():
    assert sort_even([42]) == [42]

def test_two_elements():
    assert sort_even([10, 20]) == [10, 20]
    assert sort_even([20, 10]) == [20, 10]

def test_even_length_unsorted():
    assert sort_even([7, 2, 1, 3]) == [1, 2, 7, 3]

def test_odd_length_unsorted():
    assert sort_even([9, 2, 1, 4, 5]) == [1, 2, 5, 4, 9]

def test_negative_numbers():
    assert sort_even([-1, 5, -3, 2, 0]) == [-3, 5, -1, 2, 0]
