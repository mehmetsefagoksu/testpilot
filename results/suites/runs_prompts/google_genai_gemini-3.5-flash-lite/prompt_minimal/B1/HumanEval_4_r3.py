import pytest
from solution import mean_absolute_deviation


def test_mean_absolute_deviation_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0, 0.0]) == 0.0


def test_mean_absolute_deviation_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # [-2, 0, 2] -> mean = 0 -> | -2-0 | + | 0-0 | + | 2-0 | = 4 / 3 = 1.333...
    mad = mean_absolute_deviation([-2.0, 0.0, 2.0])
    assert pytest.approx(mad) == 4.0 / 3.0
