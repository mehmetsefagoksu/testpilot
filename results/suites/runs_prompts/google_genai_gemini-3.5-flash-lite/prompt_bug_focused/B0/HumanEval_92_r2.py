from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_sum_combinations():
    # x + y == z
    assert any_int(1, 2, 3) is True
    # x + z == y
    assert any_int(1, 3, 2) is True
    # y + z == x
    assert any_int(3, 1, 2) is True

def test_no_sum_matches():
    assert any_int(1, 1, 1) is False
    assert any_int(10, 5, 2) is False
    assert any_int(0, 0, 1) is False

def test_zero_and_negatives():
    assert any_int(0, 0, 0) is True
    assert any_int(-5, -2, -7) is True
    assert any_int(-3, 2, -1) is True
    assert any_int(5, -5, 0) is True

def test_non_integers():
    # Floats that equal integer values mathematically
    assert any_int(5.0, 2.0, 7.0) is False
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False
    
    # Booleans (subclass of int in Python, but let's check standard non-int behaviour)
    # Note: isinstance(True, int) is True in Python, so if the implementation uses isinstance(..., int),
    # booleans might be treated as integers. The implementation uses isinstance(x, int),
    # so let's verify what happens with strings/floats/etc.
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False
    assert any_int(None, 2, 7) is False
