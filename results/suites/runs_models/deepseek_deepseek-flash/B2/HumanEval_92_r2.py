from solution import *


def test_positive_sum_first_two():
    assert any_int(5, 2, 7) is True
    assert any_int(2, 5, 7) is True


def test_sum_in_different_positions():
    assert any_int(7, 5, 2) is True
    assert any_int(7, 2, 5) is True
    assert any_int(2, 7, 5) is True
    assert any_int(5, 7, 2) is True


def test_no_number_is_sum_of_others():
    assert any_int(3, 2, 2) is False
    assert any_int(1, 2, 4) is False
    assert any_int(1, 1, 1) is False


def test_negative_numbers():
    assert any_int(3, -2, 1) is True
    assert any_int(-2, 3, 1) is True
    assert any_int(-1, -2, -3) is True
    assert any_int(1, 2, -3) is False


def test_zero_cases():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 5, 4) is False


def test_floats_return_false():
    assert any_int(3.6, -2.2, 2) is False
    assert any_int(1.0, 2.0, 3.0) is False
    assert any_int(1.5, 1.5, 3) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(1, 2.0, 3) is False


def test_bools_are_ints():
    # bool is a subclass of int in Python
    assert any_int(True, True, 2) is True
    assert any_int(False, 0, 0) is True
    assert any_int(True, 1, 5) is False


def test_non_numeric_types_return_false():
    assert any_int("1", 2, 3) is False
    assert any_int(1, "2", 3) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 1, 2) is False
