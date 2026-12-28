from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([0.0, 10.0]) == [0.0, 1.0]


def test_two_elements_reversed():
    assert rescale_to_unit([10.0, 0.0]) == [1.0, 0.0]


def test_negative_numbers():
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_all_negative():
    assert rescale_to_unit([-10.0, -5.0, 0.0]) == [0.0, 0.5, 1.0]


def test_descending():
    assert rescale_to_unit([5.0, 4.0, 3.0, 2.0, 1.0]) == [1.0, 0.75, 0.5, 0.25, 0.0]


def test_unsorted_order():
    assert rescale_to_unit([3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0, 6.0]) == [
        (3 - 1) / 8, 0.0, 3 / 8, 0.0, 0.5, 1.0, 1 / 8, 5 / 8
    ]


def test_duplicates_at_boundaries():
    assert rescale_to_unit([0.0, 0.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_single_pair_negative_to_positive():
    assert rescale_to_unit([-3.0, 7.0]) == [0.0, 1.0]


def test_result_has_same_length():
    nums = [1.0, 2.0, 3.0]
    assert len(rescale_to_unit(nums)) == len(nums)


def test_input_not_modified():
    nums = [1.0, 2.0, 3.0]
    rescale_to_unit(nums)
    assert nums == [1.0, 2.0, 3.0]


def test_min_zero_max_one_property():
    nums = [-2.0, 3.5, 0.0, 7.2]
    out = rescale_to_unit(nums)
    assert min(out) == 0.0
    assert max(out) == 1.0


def test_mixed_values():
    out = rescale_to_unit([-1.0, 3.0])
    assert out == [0.0, 1.0]


def test_integers_input():
    assert rescale_to_unit([0, 5, 10]) == [0.0, 0.5, 1.0]


def test_middle_value_between_bounds():
    out = rescale_to_unit([2.0, 4.0, 10.0])
    assert out == [0.0, 0.25, 1.0]
