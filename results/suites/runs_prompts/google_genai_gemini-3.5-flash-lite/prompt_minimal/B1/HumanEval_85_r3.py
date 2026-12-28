from solution import add

def test_example():
    assert add([4, 2, 6, 7]) == 2

def test_odd_indices_even_elements():
    # indices:
    # 0: 1 (odd index? no, index 0 is even)
    # 1: 2 (odd index, value 2 is even) -> included (2)
    # 2: 3
    # 3: 4 (odd index, value 4 is even) -> included (4)
    assert add([1, 2, 3, 4]) == 6

def test_odd_indices_odd_elements():
    # index 1 has value 3 (odd), index 3 has value 5 (odd)
    assert add([1, 3, 3, 5]) == 0

def test_short_list():
    assert add([4]) == 0
    assert add([4, 2]) == 2
