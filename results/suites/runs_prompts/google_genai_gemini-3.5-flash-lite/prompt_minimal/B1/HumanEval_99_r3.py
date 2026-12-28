import pytest
from solution import closest_integer

def test_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_other_cases():
    assert closest_integer("15.5") == 16
    assert closest_integer("-15.5") == -16
    assert closest_integer("10.0") == 10
    assert closest_integer("10.2") == 10
    assert closest_integer("10.7") == 11
    assert closest_integer("-10.3") == -10
    assert closest_integer("-10.7") == -11
