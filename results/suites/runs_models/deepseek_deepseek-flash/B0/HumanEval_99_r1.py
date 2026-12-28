import pytest
from solution import *


def test_plain_integer_string():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("123456789") == 123456789


def test_plain_integer_negative():
    assert closest_integer("-10") == -10
    assert closest_integer("-1") == -1


def test_basic_decimal_rounding():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("15.1") == 15
    assert closest_integer("15.9") == 16


def test_negative_decimal_rounding():
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16
    assert closest_integer("-15.1") == -15
    assert closest_integer("-15.9") == -16


def test_half_positive_rounds_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("0.5") == 1
    assert closest_integer("1.5") == 2
    assert closest_integer("2.5") == 3


def test_half_negative_rounds_away_from_zero():
    assert closest_integer("-14.5") == -15
    assert closest_integer("-0.5") == -1
    assert closest_integer("-1.5") == -2
    assert closest_integer("-2.5") == -3


def test_trailing_zeros_are_stripped():
    assert closest_integer("14.50") == 15
    assert closest_integer("14.500") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("15.30") == 15
    assert closest_integer("15.70") == 16


def test_trailing_zeros_make_whole_number():
    assert closest_integer("10.0") == 10
    assert closest_integer("10.00") == 10
    assert closest_integer("-10.0") == -10


def test_values_close_to_half_but_not_equal():
    assert closest_integer("14.49") == 14
    assert closest_integer("14.51") == 15
    assert closest_integer("-14.49") == -14
    assert closest_integer("-14.51") == -15


def test_zero_forms():
    assert closest_integer("0") == 0
    assert closest_integer("0.0") == 0
    assert closest_integer("0.00") == 0
    assert closest_integer("-0") == 0
    assert closest_integer("-0.0") == 0
    assert closest_integer("0.1") == 0
    assert closest_integer("0.4") == 0


def test_large_values():
    assert closest_integer("1000000.5") == 1000001
    assert closest_integer("-1000000.5") == -1000001
    assert closest_integer("999999.4") == 999999


def test_leading_dot_formats():
    assert closest_integer(".5") == 1
    assert closest_integer("-.5") == -1
    assert closest_integer(".4") == 0
    assert closest_integer("-.4") == 0


def test_return_type_is_int():
    assert isinstance(closest_integer("10"), int)
    assert isinstance(closest_integer("14.5"), int)
    assert isinstance(closest_integer("-14.5"), int)
    assert isinstance(closest_integer("15.3"), int)
