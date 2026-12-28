from solution import *


def test_doc_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False


def test_all_positions_of_sum():
    assert any_int(5, 2, 7) is True      # x + y == z
    assert any_int(7, 5, 2) is True      # x + z == y
    assert any_int(2, 7, 5) is True      # y + z == x


def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 0, 5) is False


def test_negatives():
    assert any_int(-2, -3, -5) is True
    assert any_int(-5, 2, -3) is True
    assert any_int(-3, 2, -5) is True
    assert any_int(3, -2, 1) is True
    assert any_int(-1, -1, -3) is False


def test_large_numbers():
    assert any_int(10**9, 10**9, 2 * 10**9) is True
    assert any_int(10**9, 10**9, 10**9) is False


def test_floats_fail():
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int(1.5, 1.5, 3) is False


def test_non_numbers_fail():
    assert any_int("5", 2, 7) is False
    assert any_int(5, None, 7) is False
    assert any_int(5, 2, [7]) is False
    assert any_int(True, 1, 0) is True
    assert any_int(False, 0, 0) is True


def test_booleans_are_ints():
    # bool is a subclass of int in Python
    assert any_int(True, True, 2) is True
    assert any_int(False, 5, 5) is True
