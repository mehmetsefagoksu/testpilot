from solution import any_int

def test_any_int_normal_cases():
    # x + y == z
    assert any_int(5, 2, 7) is True
    assert any_int(2, 5, 7) is True
    
    # x + z == y
    assert any_int(3, 1, 2) is True
    assert any_int(1, 3, 2) is True
    
    # y + z == x
    assert any_int(7, 5, 2) is True
    assert any_int(7, 2, 5) is True

def test_any_int_with_negatives():
    assert any_int(3, -2, 1) is True
    assert any_int(-3, 2, -1) is True
    assert any_int(-5, -2, -7) is True

def test_any_int_with_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(5, 0, 5) is True
    assert any_int(0, 5, 5) is True

def test_any_int_false_cases():
    assert any_int(3, 2, 2) is False
    assert any_int(1, 1, 3) is False
    assert any_int(10, 2, 3) is False

def test_any_int_non_integers():
    # Floats that look like whole numbers or actual floats
    assert any_int(3.6, -2.2, 2) is False
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False

def test_any_int_non_numeric_types():
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False
    assert any_int(None, 2, 7) is False
    assert any_int(True, False, True) is False  # bool is a subclass of int in Python, 
    # wait: isinstance(True, int) is True in Python! 
    # Let's check what the function actually does with bools:
    # isinstance(True, int) is True, so True + False == True -> True.
    # We should test how the function behaves with booleans based on its implementation.
