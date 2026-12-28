from solution import add

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_odd_indices_even_elements():
    # Index 1: 3 (odd, not even) -> skip
    # Index 3: 4 (even, at odd index) -> include
    # Index 5: 6 (even, at odd index) -> include
    # Total = 4 + 6 = 10
    assert add([1, 3, 2, 4, 5, 6]) == 10

def test_odd_indices_no_even_elements():
    assert add([1, 3, 5, 7]) == 0

def test_even_indices_even_elements_ignored():
    # Even elements at even indices (index 0, 2) should be ignored
    assert add([2, 3, 4, 5]) == 0

def test_single_element():
    assert add([5]) == 0
    assert add([4]) == 0

def test_two_elements():
    # Index 1 is odd
    assert add([1, 2]) == 2
    assert add([1, 3]) == 0

def test_negative_numbers():
    # Index 1: -2 (even, at odd index)
    # Index 3: -4 (even, at odd index)
    # Total = -6
    assert add([1, -2, 3, -4]) == -6
