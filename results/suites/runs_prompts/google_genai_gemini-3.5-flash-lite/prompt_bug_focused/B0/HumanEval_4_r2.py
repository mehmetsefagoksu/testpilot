import pytest
from solution import mean_absolute_deviation


def test_mad_basic():
    # Example from docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mad_identical_elements():
    # When all elements are the same, MAD should be 0.0
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mad_negative_numbers():
    # Testing with negative numbers and mixed signs
    # Numbers: [-2.0, 0.0, 2.0]
    # Mean: 0.0
    # Absolute differences: | -2 - 0 |, | 0 - 0 |, | 2 - 0 | -> 2, 0, 2
    # Sum: 4.0, Len: 3, MAD: 4.0 / 3.0
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mad_floats():
    # Testing precision with fractional values
    numbers = [1.5, 2.5, 5.5]
    # Mean = (1.5 + 2.5 + 5.5) / 3 = 9.5 / 3 = 3.1666...
    # Diffs: |1.5 - 3.166...|, |2.5 - 3.166...|, |5.5 - 3.166...|
    mean = sum(numbers) / len(numbers)
    expected = sum(abs(x - mean) for x in numbers) / len(numbers)
    assert mean_absolute_deviation(numbers) == pytest.approx(expected)


def test_mad_empty_list_raises_zero_division():
    # Empty list should raise ZeroDivisionError due to len(numbers) being 0
    with pytest.raises(ZeroDivisionError):
    # type: ignore[arg-type]
        mean_absolute_deviation([])
