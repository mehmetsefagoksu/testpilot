from solution import maximum

def test_maximum_basic_example():
    arr = [-3, -4, 5]
    k = 3
    assert maximum(arr, k) == [-4, -3, 5]

def test_maximum_duplicates():
    arr = [4, -4, 4]
    k = 2
    assert maximum(arr, k) == [4, 4]

def test_maximum_single_element():
    arr = [-3, 2, 1, 2, -1, -2, 1]
    k = 1
    assert maximum(arr, k) == [2]

def test_maximum_k_zero():
    arr = [1, 2, 3, 4, 5]
    k = 0
    assert maximum(arr, k) == []

def test_maximum_k_equals_len():
    arr = [10, -5, 2]
    k = 3
    assert maximum(arr, k) == [-5, 2, 10]

def test_maximum_negative_numbers():
    arr = [-10, -20, -5, -1]
    k = 2
    assert maximum(arr, k) == [-5, -1]

def test_maximum_all_same_elements():
    arr = [7, 7, 7, 7]
    k = 3
    assert maximum(arr, k) == [7, 7, 7]
