from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_and_sums():
    # x + y == z
    assert any_int(1, 2, 3) is True
    # x + z == y
    assert any_int(1, 3, 2) is True
    # y + z == x
    assert any_int(3, 1, 2) is True

def test_non_integers():
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int("5", 2, 7) is False
    assert any_int(None, 2, 7) is False

def test_bool_subclass_int():
    # In Python, True and False are instances of int.
    assert any_int(True, False, True) is True

def test_negative_numbers():
    assert any_int(-1, -2, -3) is True
    assert any_int(-5, 2, -3) is True
    assert any_int(-3, -2, -5) is True

def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True

def test_false_cases():
    assert any_int(1, 1, 1) is False
    assert any_int(10, 2, 3) is False
