import pytest
from solution import mean_absolute_deviation

def test_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0

def test_identical_numbers():
    assert mean_absolute_deviation([5.0, 5.0, 5.0]) == 0.0

def test_single_element():
    assert mean_absolute_deviation([42.0]) == 0.0

def test_negative_numbers():
    # [-2.0, -1.0, 1.0, 2.0] mean = 0.0
    # abs diffs: 2.0, 1.0, 1.0, 2.0 -> sum = 6.0 / 4 = 1.5
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5
