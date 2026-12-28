from solution import *


def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False


def test_each_position_is_the_sum():
    assert any_int(1, 2, 3) is True
    assert any_int(3, 1, 2) is True
    assert any_int(2, 3, 1) is True


def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 1, 2) is False


def test_negatives():
    assert any_int(-1, -2, -3) is True
    assert any_int(-3, 1, -2) is True
    assert any_int(-3, 1, 2) is False
    assert any_int(-5, 0, -5) is True
    assert any_int(-1, -2, 5) is False


def test_floats_return_false():
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(1.5, 0.5, 2) is False
    assert any_int(0.0, 0.0, 0.0) is False


def test_booleans_are_ints_subclass():
    assert any_int(True, 1, 2) is True
    assert any_int(True, False, 1) is True
    assert any_int(True, True, 2) is True


def test_bool_sum_not_matching():
    assert any_int(True, True, 3) is False
    assert any_int(False, False, 1) is False


def test_bool_mixed_with_float():
    assert any_int(True, 1.0, 1) is False
