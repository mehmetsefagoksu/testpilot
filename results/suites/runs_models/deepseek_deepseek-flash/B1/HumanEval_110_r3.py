import pytest

from solution import *


def test_docstring_example_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_docstring_example_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_lst1_already_all_even():
    assert exchange([2, 4, 6, 8], [1, 3, 5]) == "YES"


def test_lst1_all_even_empty_lst2():
    assert exchange([2, 4], []) == "YES"


def test_lst1_no_odds_needs_nothing():
    assert exchange([0, 0, 0], [1, 3, 5, 7]) == "YES"


def test_lst2_no_evens_lst1_no_odds():
    assert exchange([2, 2], [1, 3]) == "YES"


def test_lst2_no_evens_lst1_has_odds():
    assert exchange([2, 1], [1, 3]) == "NO"


def test_single_odd_single_even():
    assert exchange([1], [2]) == "YES"


def test_single_odd_single_odd():
    assert exchange([1], [3]) == "NO"


def test_single_even_single_odd():
    assert exchange([2], [3]) == "YES"


def test_more_odds_than_usable_evens():
    assert exchange([1, 3, 5, 7], [2, 4, 6]) == "NO"


def test_exact_number_of_evens_available():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_one_short_of_needed_evens():
    assert exchange([1, 3, 5], [2, 4, 9]) == "NO"


def test_all_odds_in_lst1_all_evens_in_lst2():
    assert exchange([1, 1, 1, 1], [2, 2, 2, 2]) == "YES"


def test_many_evens_surplus():
    assert exchange([1, 3], [2, 4, 6, 8, 10]) == "YES"


def test_negatives_odd_counted():
    # -3 is odd, -4 and -6 are even
    assert exchange([-3], [-4, -6]) == "YES"


def test_negatives_insufficient_evens():
    # -3, -1 odd; only -4 even
    assert exchange([-3, -1], [-4, -5]) == "NO"


def test_negatives_only_even_in_lst1():
    assert exchange([-2, -4], [-1, -3]) == "YES"


def test_zeros_are_even():
    assert exchange([1, 3], [0, 0]) == "YES"


def test_zeros_are_even_not_enough():
    assert exchange([1, 3, 5], [0, 0]) == "NO"


def test_large_numbers():
    assert exchange([999999], [1000000000]) == "YES"
    assert exchange([999999, 1000001], [1000000000, 2]) == "YES"
    assert exchange([999999, 1000001, 1000003], [1000000000, 2]) == "NO"


def test_returns_string_type():
    assert isinstance(exchange([1, 2, 3, 4], [1, 2, 3, 4]), str)
    assert isinstance(exchange([1, 2, 3, 4], [1, 5, 3, 4]), str)


def test_inputs_not_mutated():
    lst1 = [1, 2, 3, 4]
    lst2 = [5, 6, 7, 8]
    lst1_copy = list(lst1)
    lst2_copy = list(lst2)
    exchange(lst1, lst2)
    assert lst1 == lst1_copy
    assert lst2 == lst2_copy


def test_duplicate_values_in_both_lists():
    assert exchange([1, 1, 1], [2, 2, 2]) == "YES"
    assert exchange([1, 1, 1, 1], [2, 2, 2]) == "NO"


def test_mixed_positive_and_negative():
    assert exchange([1, -2, 3], [-4, 5, 6]) == "YES"
    assert exchange([1, -2, 3, 5], [-4, 5, 6]) == "NO"
