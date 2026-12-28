from solution import any_int

def test_any_int_sum_z():
    # x + y == z
    assert any_int(5, 2, 7) is True

def test_any_int_sum_y():
    # x + z == y
    assert any_int(2, 7, 5) is True

def test_any_int_sum_x():
    # y + z == x
    assert any_int(7, 5, 2) is True

def test_any_int_with_negatives():
    # 3 + (-2) == 1
    assert any_int(3, -2, 1) is True

def test_any_int_zeros():
    # 0 + 0 == 0
    assert any_int(0, 0, 0) is True

def test_any_int_not_matching():
    # Sum condition not met
    assert any_int(3, 2, 2) is False

def test_any_int_floats():
    # Non-integer inputs should return False
    assert any_int(3.6, -2.2, 2) is False

def test_any_int_mixed_types_float_int():
    assert any_int(5, 2, 7.0) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5.0, 2, 7) is False

def test_any_int_mixed_types_string_bool():
    # Booleans are technically a subclass of int in Python, but let's test typical non-ints
    assert any_int("5", 2, 7) is False
    assert any_int(5, None, 7) is False
