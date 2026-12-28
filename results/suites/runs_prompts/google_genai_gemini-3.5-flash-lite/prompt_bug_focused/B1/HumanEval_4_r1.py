from solution import mean_absolute_deviation
import pytest

def test_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0

def test_identical_numbers():
    assert mean_absolute_deviation([5.0, 5.0, 5.0]) == 0.0

def test_negative_numbers():
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == pytest.approx(4.0 / 3.0)

def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0

def test_empty_list():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])

def test_ints():
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0

def test_floats_precision():
    # Test with non-integer floats
    res = mean_absolute_deviation([1.5, 2.5, 3.5])
    # mean = 2.5, diffs = [|-1.0|, |0.0|, |1.0|] -> sum = 2.0 -> / 3 = 2/3
    assert res == pytest.approx(2.0 / 3.0)
