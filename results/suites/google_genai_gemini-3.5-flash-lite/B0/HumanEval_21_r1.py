from solution import *


def test_rescale_standard():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_two_elements():
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]


def test_rescale_with_negatives():
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]


def test_rescale_all_negative():
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_rescale_decimals():
    result = rescale_to_unit([1.5, 2.5, 3.5])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_unordered():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]
