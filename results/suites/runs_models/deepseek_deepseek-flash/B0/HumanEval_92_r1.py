from solution import *


def test_docstring_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False


def test_each_position_is_the_sum():
    # z is the sum
    assert any_int(1, 2, 3) is True
    # y is the sum
    assert any_int(1, 3, 2) is True
    # x is the sum
    assert any_int(3, 1, 2) is True


def test_negatives():
    assert any_int(-1, -2, -3) is True
    assert any_int(-5, 2, -3) is True
    assert any_int(5, -2, 3) is True
    assert any_int(-3, -2, 5) is True
    assert any_int(-1, -2, -4) is False


def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 1, 2) is False
    assert any_int(-5, 0, 5) is False


def test_no_relation_is_false():
    assert any_int(1, 1, 1) is False
    assert any_int(1, 2, 4) is False
    assert any_int(10, 20, 40) is False
    assert any_int(1, 2, 4) is False


def test_large_integers():
    assert any_int(1_000_000, 2_000_000, 3_000_000) is True
    assert any_int(1_000_000, 2_000_000, 4_000_000) is False


def test_non_integers_in_any_position_return_false():
    # Float values, even if mathematically summing correctly
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int(1.5, 2.5, 4) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(3.0, 1, 2) is False
    assert any_int(3, 1.0, 2) is False


def test_non_numeric_types_return_false():
    assert any_int("1", 2, 3) is False
    assert any_int(1, "2", 3) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 1, 1) is False
    assert any_int(1, None, 1) is False
    assert any_int(1, 1, None) is False
    assert any_int([1], 2, 3) is False


def test_booleans_are_ints_subclass():
    # bool is a subclass of int in Python, and behaves as 0/1 here
    assert any_int(True, 1, 2) is True
    assert any_int(True, False, 1) is True
    assert any_int(False, False, False) is True
    assert any_int(True, True, 1) is False


def test_return_type_is_bool():
    assert isinstance(any_int(5, 2, 7), bool)
    assert isinstance(any_int(3, 2, 2), bool)
    assert isinstance(any_int(1.0, 2, 3), bool)
