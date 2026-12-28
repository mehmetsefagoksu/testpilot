import pytest

from solution import *


def test_integer_string():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("1") == 1
    assert closest_integer("-1") == -1
    assert closest_integer("123456789") == 123456789
    assert closest_integer("-123456789") == -123456789


def test_simple_decimals():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("0.4") == 0
    assert closest_integer("0.6") == 1
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16


def test_half_away_from_zero_positive():
    assert closest_integer("14.5") == 15
    assert closest_integer("0.5") == 1
    assert closest_integer("1.5") == 2
    assert closest_integer("2.5") == 3
    assert closest_integer("100.5") == 101


def test_half_away_from_zero_negative():
    assert closest_integer("-14.5") == -15
    assert closest_integer("-0.5") == -1
    assert closest_integer("-1.5") == -2
    assert closest_integer("-2.5") == -3
    assert closest_integer("-100.5") == -101


def test_trailing_zeros_keep_half_behaviour():
    # trailing zeros are stripped so ".50" behaves like ".5"
    assert closest_integer("14.50") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("0.50") == 1
    assert closest_integer("-0.50") == -1
    assert closest_integer("15.30") == 15
    assert closest_integer("15.70") == 16


def test_decimal_point_only_value():
    # "10." becomes "10" after stripping zeros
    assert closest_integer("10.") == 10
    assert closest_integer("-10.") == -10
    assert closest_integer("0.") == 0


def test_leading_zeros():
    assert closest_integer("01") == 1
    assert closest_integer("00.4") == 0
    assert closest_integer("00.5") == 1


def test_negative_zero_is_zero():
    assert closest_integer("-0") == 0
    assert closest_integer("-0.4") == 0


def test_large_values():
    assert closest_integer("1000000.5") == 1000001
    assert closest_integer("-1000000.5") == -1000001


def test_result_is_int_type():
    assert isinstance(closest_integer("3.5"), int)
    assert isinstance(closest_integer("-3.5"), int)
    assert isinstance(closest_integer("7"), int)


def test_below_half_rounds_toward_zero_negative():
    assert closest_integer("-14.49") == -14
    assert closest_integer("14.49") == 14
    assert closest_integer("-14.51") == -15
    assert closest_integer("14.51") == 15


def test_three_decimal_places():
    assert closest_integer("1.999") == 2
    assert closest_integer("-1.999") == -2
    assert closest_integer("1.001") == 1


def test_empty_string_raises():
    with pytest.raises(ValueError):
        closest_integer("")
