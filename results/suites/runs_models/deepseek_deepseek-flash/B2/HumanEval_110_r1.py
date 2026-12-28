from solution import *


def test_docstring_examples():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_in_lst1():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_all_odd_in_lst1_and_enough_evens_in_lst2():
    assert exchange([1, 3], [2, 4]) == "YES"


def test_all_odd_in_lst1_and_not_enough_evens_in_lst2():
    assert exchange([1, 3, 5], [2, 4, 7]) == "NO"


def test_single_element_lists():
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [3]) == "NO"
    assert exchange([2], [3]) == "YES"


def test_no_odds_in_lst1_no_evens_in_lst2():
    assert exchange([2, 4], [1, 3]) == "YES"


def test_zero_counts_as_even():
    assert exchange([0, 1], [0]) == "YES"
    assert exchange([1, 3], [0, 0]) == "YES"
    assert exchange([1, 3, 5], [0, 0]) == "NO"


def test_exact_boundary_counts():
    assert exchange([1, 3], [2, 4, 5]) == "YES"
    assert exchange([1, 3, 5], [2, 4, 5]) == "NO"


def test_negative_numbers():
    assert exchange([-1, -3], [-2, -4]) == "YES"
    assert exchange([-1, -3, -5], [-2, -4]) == "NO"
    assert exchange([-2, -4], [-1, -3]) == "YES"


def test_empty_lst2_with_all_even_lst1():
    assert exchange([2, 4], []) == "YES"
    assert exchange([1, 2], []) == "NO"


def test_long_lists():
    lst1 = [1] * 10 + [2] * 10
    lst2 = [2] * 10
    assert exchange(lst1, lst2) == "YES"
    lst1 = [1] * 11 + [2] * 9
    assert exchange(lst1, lst2) == "NO"
