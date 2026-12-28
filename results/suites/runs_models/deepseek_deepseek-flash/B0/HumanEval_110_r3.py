from solution import *


def test_exchange_example_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_exchange_example_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_lst1():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_all_even_lst1_empty_odd_count():
    # No odds to replace, so even with no evens in lst2 it's YES
    assert exchange([2, 4], [1, 3]) == "YES"


def test_need_exact_number_of_evens():
    assert exchange([1, 2, 3], [4, 6, 7]) == "YES"


def test_not_enough_evens():
    assert exchange([1, 2, 3], [4, 7, 7]) == "NO"


def test_single_odd_yes():
    assert exchange([1], [2]) == "YES"


def test_single_odd_no():
    assert exchange([1], [3]) == "NO"


def test_single_even_yes():
    assert exchange([2], [3]) == "YES"


def test_single_even_yes_even_other():
    assert exchange([2], [4]) == "YES"


def test_more_evens_than_odds():
    assert exchange([1, 2, 3, 4, 5], [2, 4, 6]) == "YES"


def test_fewer_evens_than_odds():
    assert exchange([1, 3, 5, 7], [2, 4]) == "NO"


def test_equal_evens_and_odds():
    assert exchange([1, 3], [2, 4]) == "YES"


def test_zero_in_lst1_is_even():
    assert exchange([0, 1], [4]) == "YES"


def test_zero_in_lst2_is_even():
    assert exchange([1, 3], [0, 2]) == "YES"


def test_odd_count_only_zero_evens_in_lst2():
    assert exchange([1], [0]) == "YES"


def test_large_lists_yes():
    assert exchange([1] * 50, [2] * 50) == "YES"


def test_large_lists_no():
    assert exchange([1] * 50, [2] * 49) == "NO"


def test_mixed_lists_boundary():
    assert exchange([1, 1, 1], [2, 2, 1]) == "NO"


def test_mixed_lists_boundary_yes():
    assert exchange([1, 1, 1], [2, 2, 2]) == "YES"
