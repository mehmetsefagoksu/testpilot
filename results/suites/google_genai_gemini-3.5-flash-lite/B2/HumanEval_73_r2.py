from solution import smallest_change

def test_examples():
    assert smallest_change([1,2,3,5,4,7,9,6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_edge_cases():
    assert smallest_change([]) == 0
    assert smallest_change([1]) == 0
    assert smallest_change([1, 1]) == 0
    assert smallest_change([1, 2]) == 1
    assert smallest_change([1, 2, 2, 1]) == 0
    assert smallest_change([1, 2, 3, 1]) == 1
