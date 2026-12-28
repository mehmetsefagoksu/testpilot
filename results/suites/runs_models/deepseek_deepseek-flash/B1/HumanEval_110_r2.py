from solution import *


def test_example_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_example_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_first_list():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_all_even_first_list_no_evens_second():
    assert exchange([2, 4, 6], [1, 3, 5, 7, 9]) == "YES"


def test_all_odd_first_list_all_odd_second():
    assert exchange([1, 3, 5], [7, 9, 11]) == "NO"


def test_all_odd_first_list_enough_evens_second():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_all_odd_first_list_short_one_even():
    assert exchange([1, 3, 5], [2, 4, 7]) == "NO"


def test_single_element_odd_first_odd_second():
    assert exchange([1], [3]) == "NO"


def test_single_element_odd_first_even_second():
    assert exchange([1], [2]) == "YES"


def test_single_element_even_first():
    assert exchange([2], [3]) == "YES"


def test_empty_first_list():
    assert exchange([], [1, 3, 5]) == "YES"


def test_empty_second_list_no_odds():
    assert exchange([2, 4], []) == "YES"


def test_empty_second_list_with_odds():
    assert exchange([1, 2], []) == "NO"


def test_both_empty():
    assert exchange([], []) == "YES"


def test_negatives_odd_counted_as_odd():
    # -3 % 2 == 1 in Python, so -3 counts as odd
    assert exchange([-3, -1], [1, 3]) == "NO"


def test_negatives_odd_with_even_partner():
    assert exchange([-3, -1], [2, 4]) == "YES"


def test_negative_even_ignored():
    assert exchange([-2, 4], []) == "YES"


def test_zeros_are_even():
    assert exchange([0, 0], []) == "YES"


def test_zeros_in_second_list_can_cover_odds():
    assert exchange([1, 3], [0, 0]) == "YES"


def test_more_evens_than_odds():
    assert exchange([1, 2, 3], [2, 4, 6, 8]) == "YES"


def test_more_odds_than_evens():
    assert exchange([1, 3, 5, 7], [2, 4, 6]) == "NO"


def test_exactly_balanced():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_balanced_with_extra_odds_in_second():
    assert exchange([1, 3], [2, 4, 5, 7]) == "YES"


def test_large_values():
    assert exchange([1000001, 1000002], [1000003, 1000004]) == "YES"


def test_large_odd_values_insufficient():
    assert exchange([1000001, 1000003], [1000005, 1000007]) == "NO"
