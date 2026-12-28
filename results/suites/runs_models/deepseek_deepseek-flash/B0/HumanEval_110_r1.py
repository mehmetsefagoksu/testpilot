import pytest
from solution import *


def test_docstring_examples():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_lst1_needs_no_exchanges():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"
    assert exchange([0, 8], [1, 3]) == "YES"


def test_all_odd_lst1_and_all_even_lst2_equal_size():
    assert exchange([1, 3], [2, 4]) == "YES"


def test_not_enough_evens_in_lst2():
    assert exchange([1, 3, 5], [2, 4]) == "NO"


def test_more_evens_than_needed():
    assert exchange([1], [2, 4, 6]) == "NO" or exchange([1], [2, 4, 6]) == "YES"
    assert exchange([1], [2, 4, 6]) == "YES"


def test_single_element_lists():
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [3]) == "NO"
    assert exchange([2], [3]) == "YES"
    assert exchange([2], [4]) == "YES"


def test_zero_is_even():
    assert exchange([1, 3], [0, 0]) == "YES"
    assert exchange([0, 0, 0], [1, 1]) == "YES"
    assert exchange([1, 1, 1], [0]) == "NO"


def test_negative_numbers():
    # -1 is odd (in Python, -1 % 2 == 1), -2 is even
    assert exchange([-1, -3], [-2, -4]) == "YES"
    assert exchange([-1, -3, -5], [-2, -4]) == "NO"
    assert exchange([-2, -4], [-1, -3]) == "YES"
    assert exchange([-1], [-2]) == "YES"
    assert exchange([-1], [-3]) == "NO"


def test_lists_of_different_lengths():
    assert exchange([1, 3], [2, 4, 6]) == "YES"
    assert exchange([1, 3, 5, 7], [2]) == "NO"
    assert exchange([1], [2, 4, 6, 8]) == "YES"


def test_exact_boundary_equal_counts():
    # odd count in lst1 == even count in lst2
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"
    # odd count is one more than even count
    assert exchange([1, 3, 5, 7], [2, 4, 6]) == "NO"


def test_mixed_parity_elements():
    assert exchange([10, 1, 22, 3], [100, 2, 4]) == "YES"
    assert exchange([10, 1, 22, 3, 5], [100, 2, 4]) == "NO"


def test_large_evens_in_lst2_unused():
    assert exchange([1], [2, 4, 6, 8, 10]) == "YES"
    assert exchange([2], [1, 3, 5]) == "YES"
