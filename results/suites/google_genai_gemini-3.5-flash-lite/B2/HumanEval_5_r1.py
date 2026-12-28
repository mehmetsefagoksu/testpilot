from solution import intersperse

def test_empty():
    assert intersperse([], 4) == []

def test_multiple():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]

def test_single():
    assert intersperse([1], 4) == [1]
