import pytest

from solution import any_int


def test_docstring_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False


def test_true_when_third_is_sum():
    assert any_int(1, 2, 3) is True
    assert any_int(10, 15, 25) is True


def test_true_when_each_argument_is_the_sum():
    assert any_int(3, 1, 2) is True   # y + z == x
    assert any_int(2, 3, 1) is True   # x + z == y
    assert any_int(1, 2, 3) is True   # x + y == z


def test_all_permutations_of_triple():
    from itertools import permutations
    for perm in permutations([4, 6, 10]):
        assert any_int(*perm) is True


def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 0, 1) is False
    assert any_int(0, 1, 0) is False
    assert any_int(1, 0, 0) is False


def test_negatives():
    assert any_int(-1, -2, -3) is True
    assert any_int(-5, 2, -3) is True
    assert any_int(-3, 5, 2) is True
    assert any_int(-1, -2, -4) is False
    assert any_int(-1, 1, 0) is True


def test_non_matching_integers():
    assert any_int(1, 2, 4) is False
    assert any_int(100, 200, 400) is False
    assert any_int(7, 7, 7) is False


def test_floats_always_false():
    assert any_int(3.6, -2.2, 2) is False
    assert any_int(0.5, 0.5, 1) is False
    assert any_int(1.0, 2, 3) is False
    assert any_int(3, 2.0, 1) is False
    assert any_int(3, 2, 1.0) is False
    assert any_int(1.0, 1.0, 2.0) is False


def test_bools_are_passed_as_int_type():
    # bool is a subclass of int in Python
    assert any_int(True, True, 2) is True
    assert any_int(True, False, 1) is True


def test_non_integer_types_return_false():
    assert any_int("3", 2, 1) is False
    assert any_int(1, "2", 3) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 2, 3) is False
    assert any_int(1, None, None) is False
    assert any_int([1], 2, 3) is False
    assert any_int(1, 2, [3]) is False


def test_returns_real_bool():
    assert any_int(1, 2, 3) is True
    assert any_int(1, 2, 4) is False
    assert any_int(1.5, 2, 3) is False


def test_large_numbers():
    assert any_int(10**12, 10**12, 2 * 10**12) is True
    assert any_int(10**12, 10**12, 2 * 10**12 + 1) is False
