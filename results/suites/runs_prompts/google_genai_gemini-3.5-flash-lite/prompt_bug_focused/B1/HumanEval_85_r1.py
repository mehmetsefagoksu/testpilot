from solution import add

def test_add_example():
    assert add([4, 2, 6, 7]) == 2

def test_add_single_element():
    assert add([5]) == 0
    assert add([4]) == 0

def test_add_odd_indices_even_elements():
    # indices: 0, 1, 2, 3
    # elements: [1, 2, 3, 4] -> indices 1 and 3 are 2 and 4 (both even)
    assert add([1, 2, 3, 4]) == 6

def test_add_odd_indices_odd_elements():
    # indices: 0, 1, 2, 3
    # elements: [1, 3, 3, 5] -> indices 1 and 3 are 3 and 5 (both odd)
    assert add([1, 3, 3, 5]) == 0

def test_add_mixed():
    # indices: 0, 1, 2, 3, 4, 5
    # elements: [10, 2, 30, 4, 50, 6]
    # odd indices: 1 (2), 3 (4), 5 (6) -> all even -> 2 + 4 + 6 = 12
    assert add([10, 2, 30, 4, 50, 6]) == 12

def test_add_negative_numbers():
    # indices: 0, 1, 2, 3
    # elements: [1, -2, 3, -4] -> odd indices are -2 and -4 (even numbers) -> -6
    assert add([1, -2, 3, -4]) == -6
