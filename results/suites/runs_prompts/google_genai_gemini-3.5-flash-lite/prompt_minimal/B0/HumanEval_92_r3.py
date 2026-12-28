import pytest
from solution import any_int

def test_any_int_valid_cases():
    # x + y == z
    assert any_int(5, 2, 7) is True
    assert any_int(2, 5, 7) is True
    
    # x + z == y
    assert any_int(3, -2, 1) is True
    assert any_int(1, -2, 3) is True
    
    # y + z == x
    assert any_int(7, 5, 2) is True

def test_any_int_invalid_sums():
    assert any_int(3, 2, 2) is False
    assert any_int(1, 1, 3) is False
    assert any_int(0, 0, 1) is False

def test_any_int_with_floats():
    assert any_int(3.6, -2.2, 2) is False
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False

def test_any_int_zero_and_negatives():
    assert any_int(0, 0, 0) is True
    assert any_int(-1, -1, -2) is True
    assert any_int(-5, 2, -3) is True
