import pytest
from solution import mean_absolute_deviation


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_single_negative_element():
    assert mean_absolute_deviation([-7.5]) == 0.0


def test_two_elements():
    # mean = 5, deviations: 3, 3 -> 3
    assert mean_absolute_deviation([2.0, 8.0]) == pytest.approx(3.0)


def test_all_identical_elements():
    assert mean_absolute_deviation([4.0, 4.0, 4.0, 4.0]) == 0.0


def test_all_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0


def test_negative_numbers():
    # [-4, -2, -1, -1] -> mean -2, deviations 2, 0, 1, 1 -> 4/4 = 1
    assert mean_absolute_deviation([-4.0, -2.0, -1.0, -1.0]) == pytest.approx(1.0)


def test_mixed_sign_numbers():
    # [-2, 0, 2] -> mean 0, deviations 2, 0, 2 -> 4/3
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == pytest.approx(4.0 / 3.0)


def test_fractional_mean():
    # [1, 2] -> mean 1.5, deviations 0.5, 0.5 -> 0.5
    assert mean_absolute_deviation([1.0, 2.0]) == pytest.approx(0.5)


def test_non_integer_result():
    # [0, 0, 10] -> mean 10/3, deviations 10/3, 10/3, 20/3 -> (40/3)/3 = 40/9
    assert mean_absolute_deviation([0.0, 0.0, 10.0]) == pytest.approx(40.0 / 9.0)


def test_decimals():
    # [1.5, 2.5, 3.5] -> mean 2.5, deviations 1, 0, 1 -> 2/3
    assert mean_absolute_deviation([1.5, 2.5, 3.5]) == pytest.approx(2.0 / 3.0)


def test_larger_dataset():
    # mean = 3, deviations: 2,1,0,1,2 -> 6/5
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)


def test_large_scale_values():
    # [0, 1000000] -> mean 500000, deviations 500000 each -> 500000
    assert mean_absolute_deviation([0.0, 1000000.0]) == pytest.approx(500000.0)


def test_empty_list_raises():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_returns_float():
    result = mean_absolute_deviation([1, 2, 3, 4])
    assert isinstance(result, float)
