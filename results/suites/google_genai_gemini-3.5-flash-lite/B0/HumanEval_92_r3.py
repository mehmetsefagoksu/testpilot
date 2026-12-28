from solution import any_int

def test_example_cases():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_all_integers_valid_sums():
    # x + y == z
    assert any_int(1, 2, 3) is True
    # x + z == y
    assert any_int(1, 3, 2) is True
    # y + z == x
    assert any_int(3, 1, 2) is True

def test_all_integers_invalid_sums():
    assert any_int(1, 1, 1) is False
    assert any_int(0, 0, 0) is True  # 0 + 0 == 0
    assert any_int(5, 5, 11) is False

def test_negative_integers():
    assert any_int(-1, -2, -3) is True  # -1 + (-2) == -3
    assert any_int(-5, 2, -3) is True   # -5 + 2 == -3
    assert any_int(-1, -1, -2) is True  # -1 + (-1) == -2

def test_non_integer_types():
    # Floats
    assert any_int(5.0, 2.0, 7.0) is False
    assert any_int(1, 2, 3.0) is False
    
    # Booleans (Note: in Python, bool is a subclass of int, but standard type checking 
    # using isinstance(..., int) returns True for booleans. Let's check how the function behaves.)
    # In the function: isinstance(True, int) is True.
    # 1 + 0 == 1 -> any_int(True, False, True) should evaluate based on function logic.
    # Let's test non-integer types like strings, lists, none:
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False
    assert any_int(None, 2, 7) is False
    assert any_int(5, [2], 7) is False
