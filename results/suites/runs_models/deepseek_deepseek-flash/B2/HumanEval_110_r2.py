from solution import *


def test_examples():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_first():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"
    assert exchange([2, 4, 6], []) == "YES"


def test_all_odd_first_no_evens():
    assert exchange([1, 3, 5], [1, 3, 5]) == "NO"


def test_boundary_equal():
    assert exchange([1, 3], [2, 4]) == "YES"
    assert exchange([1, 3, 5], [2, 4]) == "NO"


def test_single_element():
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [1]) == "YES"


def test_zeros_and_negatives():
    assert exchange([0, -2, -4], [1, 3]) == "YES"
    assert exchange([-1, -3], [-2, 0]) == "YES"
    assert exchange([-1, -3, -5], [-2]) == "NO"


def test_larger_lists():
    assert exchange([1, 1, 1, 1], [2, 2, 2, 2]) == "YES"
    assert exchange([1, 1, 1, 1, 1], [2, 2, 2, 2]) == "NO"
