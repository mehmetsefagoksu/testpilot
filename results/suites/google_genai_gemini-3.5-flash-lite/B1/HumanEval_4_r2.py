from solution import mean_absolute_deviation
import pytest

def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0

def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0

def test_identical_elements():
    assert mean_absolute_deviation([2.0, 2.0, 2.0, 2.0]) == 0.0

def test_negative_numbers():
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == 1.0

def test_mixed_numbers():
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == 4.0 / 3.0

def test_empty_list_raises_zero_division():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
