from solution import *
import pytest


def test_integer_string():
    assert closest_integer("10") == 10


def test_negative_integer_string():
    assert closest_integer("-10") == -10


def test_float_string():
    assert closest_integer("15.3") == 15


def test_round_up_fraction():
    assert closest_integer("15.7") == 16


def test_round_down_fraction():
    assert closest_integer("15.2") == 15


def test_half_positive_rounds_away_from_zero():
    assert closest_integer("14.5") == 15


def test_half_negative_rounds_away_from_zero():
    assert closest_integer("-14.5") == -15


def test_negative_fraction():
    assert closest_integer("-15.3") == -15
    assert closest_integer("-15.7") == -16


def test_trailing_zeros_stripped():
    assert closest_integer("14.500") == 15
    assert closest_integer("-14.50") == -15
    assert closest_integer("15.300") == 15


def test_zero():
    assert closest_integer("0") == 0
    assert closest_integer("0.0") == 0


def test_small_half_values():
    assert closest_integer("0.5") == 1
    assert closest_integer("-0.5") == -1


def test_leading_dot_half():
    assert closest_integer(".5") == 1


def test_multiple_dots_do_not_strip_zeros():
    with pytest.raises(ValueError):
        closest_integer("15.0.0")


def test_empty_string_raises_value_error():
    # The empty-string branch is unreachable: float("") raises ValueError first.
    with pytest.raises(ValueError):
        closest_integer("")


def test_non_numeric_raises_value_error():
    with pytest.raises(ValueError):
        closest_integer("abc")


def test_trailing_zeros_only_after_single_dot():
    assert closest_integer("100") == 100
    assert closest_integer("100.0") == 100
