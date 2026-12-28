from solution import *

def test_example_1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]

def test_example_2():
    assert maximum([4, -4, 4], 2) == [4, 4]

def test_example_3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]

def test_k_zero():
    assert maximum([1, 2, 3], 0) == []

def test_k_equals_len():
    arr = [1, 5, 2, 4, 3]
    assert maximum(arr, 5) == [1, 2, 3, 4, 5]

def test_duplicates():
    assert maximum([2, 2, 2, 2], 3) == [2, 2, 2]

def test_negative_numbers():
    assert maximum([-10, -5, -2, -8], 2) == [-5, -2]
