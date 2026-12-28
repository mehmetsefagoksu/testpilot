import pytest
from solution import closest_integer

def test_examples():
    assert closest_integer("10") == 10
    assert closest_integer("15.3") == 15
    assert closest_integer("14.5") == 15
    assert closest_integer("-14.5") == -15

def test_additional():
    assert closest_integer("15.5") == 16
    assert closest_integer("-15.5") == -16
    assert closest_integer("15.8") == 16
    assert closest_integer("-15.8") == -16
    assert closest_integer("15.2") == 15
    assert closest_integer("-15.2") == -15
    assert closest_integer("14.500") == 15
    assert closest_integer("-14.500") == -15
