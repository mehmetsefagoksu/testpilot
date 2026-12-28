from solution import *

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_and_sums():
    # x + y == z
    assert any_int(2, 3, 5) is True
    # x + z == y
    assert any_int(2, 5, 3) is True
    # y + z == x
    assert any_int(5, 2, 3) is True

def test_negative_integers():
    assert any_int(-3, -2, -5) is True
    assert any_int(-1, -1, -2) is True
    assert any_int(-3, 2, -1) is True

def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(5, 0, 5) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 5, 0) is True

def test_non_integers():
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False

def test_booleans():
    # Since isinstance(True, int) is True in Python, True + 2 == 3 evaluates to True
    assert any_int(True, 2, 3) is True
    assert any_int(False, 0, 0) is True

def test_non_numeric():
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False
    assert any_int(None, 2, 7) is False
