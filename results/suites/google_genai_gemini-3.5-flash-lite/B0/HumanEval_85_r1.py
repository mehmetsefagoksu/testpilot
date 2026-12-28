from solution import add

def test_add_example():
    # Example from docstring:
    # lst = [4, 2, 6, 7]
    # Indices: 0(4), 1(2), 2(6), 3(7)
    # Odd indices are 1 and 3. Elements at these indices are 2 and 7.
    # Even elements among them: 2 (since 7 is odd).
    # Result: 2
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    # List with 1 element (no odd indices to check)
    assert add([10]) == 0

def test_add_two_elements():
    # Indices: 0(10), 1(20)
    # Odd index 1 has 20 (even) -> sum is 20
    assert add([10, 20]) == 20

def test_add_two_elements_odd_at_odd_index():
    # Indices: 0(10), 1(21)
    # Odd index 1 has 21 (odd) -> sum is 0
    assert add([10, 21]) == 0

def test_add_multiple_odd_indices_mixed():
    # Indices:
    # 0: 1 (even index)
    # 1: 4 (odd index, even -> included)
    # 2: 3 (even index)
    # 3: 5 (odd index, odd -> excluded)
    # 4: 8 (even index)
    # 5: 6 (odd index, even -> included)
    # Sum should be 4 + 6 = 10
    assert add([1, 4, 3, 5, 8, 6]) == 10

def test_add_negative_numbers():
    # Indices:
    # 0: 0
    # 1: -2 (odd index, even -> included)
    # 2: 0
    # 3: -4 (odd index, even -> included)
    # Sum should be -2 + (-4) = -6
    assert add([0, -2, 0, -4]) == -6

def test_add_zeros():
    assert add([0, 0, 0, 0]) == 0
