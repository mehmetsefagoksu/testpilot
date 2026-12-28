from solution import *


def test_examples_from_docstring():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False


def test_true_when_any_position_holds_the_sum():
    # z is the sum of x and y
    assert any_int(1, 2, 3) is True
    # y is the sum of x and z
    assert any_int(1, 3, 2) is True
    # x is the sum of y and z
    assert any_int(3, 1, 2) is True


def test_negatives():
    assert any_int(-5, -2, -7) is True
    assert any_int(5, -3, 2) is True
    assert any_int(-3, 2, -1) is True
    assert any_int(-1, -1, -2) is True
    assert any_int(-5, -2, -8) is False


def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 5, 6) is False
    assert any_int(0, 1, 2) is False


def test_floats_always_return_false():
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(1.5, 1.5, 3) is False
    assert any_int(1.0, 2.0, 3.0) is False
    assert any_int(5.0, 2, 7) is False


def test_non_numeric_types_return_false():
    assert any_int("1", 2, 3) is False
    assert any_int(1, "2", 3) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 0, 1) is False
    assert any_int([1], 1, 1) is False


def test_bool_is_an_int_subclass():
    # bools are instances of int, so True == 1 and False == 0 may participate in the sum
    assert any_int(True, 1, 2) is True
    assert any_int(False, 0, 0) is True
    assert any_int(True, True, True) is False


def test_large_numbers():
    assert any_int(10**10, 10**10, 2 * 10**10) is True
    assert any_int(10**10, 1, 10**10) is False
    assert any_int(-10**10, 10**10, 0) is True


def test_returns_actual_booleans():
    assert any_int(1, 2, 3) is True
    assert any_int(1, 2, 4) is False
