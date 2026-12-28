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
    assert any_int(1, 2, 4) is False

def test_negatives_and_zero():
    assert any_int(0, 0, 0) is True
    assert any_int(-5, -2, -7) is True
    assert any_int(-3, 2, -1) is True
    assert any_int(0, 5, 5) is True

def test_non_integer_types():
    # Floats that look like integers
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    
    # Booleans (in Python bool is a subclass of int, but standard type checking or strict int might matter - 
    # isinstance(True, int) is True, so let's check what the function actually does)
    # The function uses `isinstance(..., int)` which returns True for bools in Python.
    # Let's test non-numeric types to be safe.
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False
    assert any_int(None, 2, 7) is False
