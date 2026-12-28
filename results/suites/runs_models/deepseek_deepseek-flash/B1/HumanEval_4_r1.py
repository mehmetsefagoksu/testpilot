import pytest

from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_two_elements():
    assert mean_absolute_deviation([0.0, 10.0]) == pytest.approx(5.0)


def test_identical_elements():
    assert mean_absolute_deviation([2.0, 2.0, 2.0, 2.0]) == pytest.approx(0.0)
    assert mean_absolute_deviation([-3.5, -3.5, -3.5]) == pytest.approx(0.0)


def test_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == pytest.approx(0.0)


def test_negative_numbers():
    # mean = -2, deviations: 1, 0, 1 -> mad = 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_mixed_signs():
    # [-2, 0, 2] -> mean = 0, deviations 2,0,2 -> 4/3
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == pytest.approx(4.0 / 3.0)


def test_unsorted_input():
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == pytest.approx(1.0)


def test_float_values():
    # [1.5, 2.5] -> mean 2.0 -> deviations 0.5, 0.5 -> 0.5
    assert mean_absolute_deviation([1.5, 2.5]) == pytest.approx(0.5)


def test_larger_dataset():
    # [1..10] mean = 5.5 -> sum |x-5.5| = 2*(4.5+3.5+2.5+1.5+0.5) = 25 -> 2.5
    assert mean_absolute_deviation([float(i) for i in range(1, 11)]) == pytest.approx(2.5)


def test_outlier():
    # [0, 0, 0, 0, 10] mean = 2 -> devs 2*4 + 8 = 16 -> 16/5 = 3.2
    assert mean_absolute_deviation([0.0, 0.0, 0.0, 0.0, 10.0]) == pytest.approx(3.2)


def test_integer_input_accepted():
    assert mean_absolute_deviation([1, 2, 3, 4]) == pytest.approx(1.0)


def test_result_is_nonnegative():
    for data in ([1.0, 2.0, 3.0], [-5.0, 10.0, 0.0], [7.0]):
        assert mean_absolute_deviation(data) >= 0.0


def test_scale_by_constant():
    # MAD scales linearly: MAD(k*x) = k * MAD(x)
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    scaled = mean_absolute_deviation([10.0, 20.0, 30.0, 40.0])
    assert scaled == pytest.approx(10.0 * base)


def test_shift_invariance():
    # shifting all values by a constant leaves MAD unchanged
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    shifted = mean_absolute_deviation([101.0, 102.0, 103.0, 104.0])
    assert shifted == pytest.approx(base)


def test_does_not_mutate_input():
    data = [4.0, 1.0, 3.0, 2.0]
    mean_absolute_deviation(data)
    assert data == [4.0, 1.0, 3.0, 2.0]


def test_empty_input_raises():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
