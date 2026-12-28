from solution import maximum

def test_example_1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]

def test_example_2():
    assert maximum([4, -4, 4], 2) == [4, 4]

def test_example_3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]

def test_k_zero():
    assert maximum([1, 2, 3], 0) == []

def test_k_equals_len():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]

def test_single_element():
    assert maximum([42], 1) == [42]

def test_duplicates():
    assert maximum([5, 5, 5, 5], 2) == [5, 5]

def test_negative_numbers():
    assert maximum([-10, -5, -20, -1], 2) == [-5, -1]
