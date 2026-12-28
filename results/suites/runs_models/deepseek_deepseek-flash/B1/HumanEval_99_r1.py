import pytest

from solution import closest_integer


def test_integer_strings():
    assert closest_integer("10") == 10
    assert closest_integer("0") == 0
    assert closest_integer("-7") == -7
    assert closest_integer("1000") == 1000


def test_example_docstring():
    assert closest_integer("15.3") == 15


def test_rounding_down_positive():
    assert closest_integer("15.3") == 15
    assert closest_integer("14.4") == 14
    assert closest_integer("0.1") == 0
    assert closest_integer("2.49") == 2


def test_rounding_up_positive():
    assert closest_integer("15.7") == 16
    assert closest_integer("0.6") == 1
    assert closest_integer("2.51") == 3
    assert closest_integer("0.9") == 1


def test_rounding_negative():
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16
    assert closest_integer("-0.4") == 0
    assert closest_integer("-0.6") == -1


def test_ties_round_away_from_zero():
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1
    assert closest_integer("2.5") == 3
    assert closest_integer("-2.5") == -3


def test_ties_with_trailing_zeros():
    assert closest_integer("14.50") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("0.500") == 1
    assert closest_integer("-0.5000") == -1


def test_trailing_zeros_removed():
    assert closest_integer("15.30") == 15
    assert closest_integer("15.60") == 16
    assert closest_integer("10.00") == 10
    assert closest_integer("-10.00") == -10
    assert closest_integer("2.5000") == 3


def test_point_five_not_tie_like_values():
    # ".5" pattern detection relies on the last two chars
    assert closest_integer("14.51") == 15
    assert closest_integer("14.49") == 14
    assert closest_integer("-14.51") == -15
    assert closest_integer("-14.49") == -14


def test_small_fractions():
    assert closest_integer("0.4") == 0
    assert closest_integer("0.49") == 0
    assert closest_integer("-0.4") == 0
    assert closest_integer("-0.49") == 0


def test_large_numbers():
    assert closest_integer("123456789") == 123456789
    assert closest_integer("123456789.5") == 123456790
    assert closest_integer("-123456789.5") == -123456790


def test_return_type_is_int():
    assert isinstance(closest_integer("10"), int)
    assert isinstance(closest_integer("15.3"), int)
    assert isinstance(closest_integer("-14.5"), int)


def test_leading_zero_values():
    assert closest_integer("007") == 7
    assert closest_integer("00.5") == 1
    assert closest_integer("-00.5") == -1
