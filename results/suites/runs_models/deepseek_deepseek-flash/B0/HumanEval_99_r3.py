import pytest
from solution import closest_integer


def test_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15


def test_positive_half_rounds_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("0.5") == 1
    assert closest_integer("2.5") == 3
    assert closest_integer("100.5") == 101


def test_negative_half_rounds_away_from_zero():
    assert closest_integer("-14.5") == -15
    assert closest_integer("-0.5") == -1
    assert closest_integer("-2.5") == -3
    assert closest_integer("-100.5") == -101


def test_regular_rounding():
    assert closest_integer("15.3") == 15
    assert closest_integer("15.7") == 16
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16
    assert closest_integer("0.1") == 0
    assert closest_integer("-0.1") == 0


def test_trailing_zeros_are_stripped():
    # "14.5000" becomes "14.5" -> equidistant -> round away from zero
    assert closest_integer("14.5000") == 15
    assert closest_integer("-14.5000") == -15
    # "14.500" -> 15
    assert closest_integer("14.500") == 15
    # "15.30" -> "15.3" -> 15
    assert closest_integer("15.30") == 15


def test_integer_strings():
    assert closest_integer("0") == 0
    assert closest_integer("10") == 10
    assert closest_integer("-10") == -10
    assert closest_integer("42") == 42
    assert closest_integer("-42") == -42


def test_zero_values():
    assert closest_integer("0") == 0
    assert closest_integer("0.0") == 0
    assert closest_integer("0.00") == 0
    assert closest_integer("-0.0") == 0
    assert closest_integer("0.4") == 0
    assert closest_integer("-0.4") == 0


def test_boundaries_just_below_half():
    assert closest_integer("14.49") == 14
    assert closest_integer("-14.49") == -14
    assert closest_integer("0.49") == 0
    assert closest_integer("-0.49") == 0


def test_boundaries_just_above_half():
    assert closest_integer("14.51") == 15
    assert closest_integer("-14.51") == -15


def test_empty_string_returns_zero():
    assert closest_integer("") == 0


def test_large_values():
    assert closest_integer("1000000.5") == 1000001
    assert closest_integer("-1000000.5") == -1000001
    assert closest_integer("1000000.4") == 1000000
