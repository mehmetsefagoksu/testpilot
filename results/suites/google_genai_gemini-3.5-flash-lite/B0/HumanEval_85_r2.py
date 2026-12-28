from solution import add

def test_add_example():
    # Example from docstring: 
    # indices: 0(4), 1(2), 2(6), 3(7)
    # odd indices: 1 (value 2, even), 3 (value 7, odd)
    # sum of even elements at odd indices: 2
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    # List with 1 element (odd index 1 does not exist)
    assert add([4]) == 0

def test_add_two_elements():
    # Even element at odd index
    assert add([1, 4]) == 4
    # Odd element at odd index
    assert add([1, 3]) == 0

def test_add_multiple_odd_indices_mixed():
    # indices: 
    # 0: 10
    # 1: 2 (even) -> count
    # 2: 30
    # 3: 5 (odd) -> ignore
    # 4: 50
    # 5: 6 (even) -> count
    assert add([10, 2, 30, 5, 50, 6]) == 8

def test_add_with_negatives():
    # Negative numbers handling for even check and values
    # indices: 
    # 1: -4 (even, negative) -> count
    # 3: -3 (odd) -> ignore
    # 5: -2 (even, negative) -> count
    assert add([1, -4, 3, -3, 5, -2]) == -6

def test_add_zeros():
    # Zero is even
    # indices:
    # 1: 0 (even) -> count
    # 3: 4 (even) -> count
    assert add([1, 0, 3, 4]) == 4
