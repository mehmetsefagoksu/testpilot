from solution import *

def test_add_example():
    assert add([4, 2, 6, 7]) == 2

def test_add_multiple_even_odd_indices():
    assert add([4, 2, 6, 4]) == 6

def test_add_odd_value_at_odd_index():
    assert add([4, 3, 6, 7]) == 0

def test_add_short_list():
    assert add([5]) == 0
    assert add([4, 2]) == 2
    assert add([4, 3]) == 0
