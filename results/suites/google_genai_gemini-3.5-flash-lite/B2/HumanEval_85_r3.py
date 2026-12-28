from solution import add

def test_add_example():
    assert add([4, 2, 6, 7]) == 2

def test_single_element():
    assert add([10]) == 0

def test_multiple_odd_indices():
    # lst[1] is 2 (even), lst[3] is 3 (odd)
    assert add([1, 2, 3, 3]) == 2

def test_all_evens_at_odd_indices():
    # lst[1] = 4, lst[3] = 6 -> 4 + 6 = 10
    assert add([1, 4, 3, 6, 5]) == 10

def test_negative_numbers():
    # lst[1] = -2 (even), lst[3] = -4 (even) -> -2 + (-4) = -6
    assert add([1, -2, 3, -4, 5]) == -6
