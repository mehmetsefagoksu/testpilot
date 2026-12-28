from solution import *


def test_example_1():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_example_2():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_example_3():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_k_zero_returns_empty_list():
    assert maximum([1, 2, 3], 0) == []


def test_k_zero_with_single_element():
    assert maximum([5], 0) == []


def test_k_equals_length_single_element():
    assert maximum([7], 1) == [7]


def test_k_equals_length_already_sorted():
    assert maximum([1, 2, 3, 4], 4) == [1, 2, 3, 4]


def test_k_equals_length_reverse_sorted():
    assert maximum([4, 3, 2, 1], 4) == [1, 2, 3, 4]


def test_k_equals_length_all_negative():
    assert maximum([-1, -2, -3], 3) == [-3, -2, -1]


def test_all_negative_k_smaller():
    assert maximum([-5, -1, -9, -3], 2) == [-3, -1]


def test_all_zeroes():
    assert maximum([0, 0, 0], 2) == [0, 0]


def test_duplicates_kept_fully():
    assert maximum([1, 1, 1, 1], 3) == [1, 1, 1]


def test_duplicates_at_boundary():
    assert maximum([0, 5, 5, 5, 2], 3) == [5, 5, 5]


def test_large_k_boundary_values():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_min_max_range_full():
    assert maximum([1000, -1000], 2) == [-1000, 1000]


def test_result_is_sorted_ascending():
    result = maximum([10, 3, 8, 1, 9, 2], 4)
    assert result == [3, 8, 9, 10]
    assert result == sorted(result)


def test_length_of_result_equals_k():
    arr = [5, 1, 9, 3, 7]
    for k in range(0, len(arr) + 1):
        assert len(maximum(list(arr), k)) == k


def test_k_does_not_lose_smallest():
    assert maximum([1, 2, 3, 4, 5], 1) == [5]


def test_negatives_and_positives_mixed():
    assert maximum([-1000, -1, 0, 1, 1000], 3) == [0, 1, 1000]
