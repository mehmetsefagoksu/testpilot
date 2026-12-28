import pytest
from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations():
    assert any_int(7, 2, 5) is True
    assert any_int(2, 7, 5) is True
    assert any_int(1, 3, -2) is True
    assert any_int(-2, 3, 1) is True

def test_non_integers():
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int(1, 1, 2.0) is False

def test_other_false_cases():
    assert any_int(1, 1, 3) is False
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
