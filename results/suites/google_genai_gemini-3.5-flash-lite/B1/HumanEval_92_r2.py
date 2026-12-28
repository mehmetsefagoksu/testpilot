from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_and_sums():
    # z = x + y
    assert any_int(2, 5, 7) is True
    assert any_int(7, 2, 5) is True
    # y = x + z
    assert any_int(3, 1, -2) is True
    assert any_int(1, 3, -2) is True
    # x = y + z
    assert any_int(7, 5, 2) is True
    # False cases where sum doesn't match
    assert any_int(1, 1, 3) is False
    assert any_int(0, 0, 0) is True

def test_non_integers():
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int(3, 2, "5") is False
    assert any_int(None, 2, 2) is False

def test_bool_behavior():
    # In Python, bool is a subclass of int, so isinstance(True, int) is True
    assert any_int(True, False, True) is True
    assert any_int(True, True, True) is False
