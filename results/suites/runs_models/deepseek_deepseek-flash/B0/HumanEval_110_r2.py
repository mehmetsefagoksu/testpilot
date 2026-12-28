from solution import *


def test_example_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_example_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_already_all_even():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_all_odd_in_lst1_all_even_in_lst2_exact():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_all_odd_in_lst1_not_enough_evens_in_lst2():
    assert exchange([1, 3, 5], [2, 4]) == "NO"


def test_all_odd_in_lst1_more_than_enough_evens_in_lst2():
    assert exchange([1, 3], [2, 4, 6]) == "YES"


def test_single_odd_lst1_single_even_lst2():
    assert exchange([1], [2]) == "YES"


def test_single_odd_lst1_single_odd_lst2():
    assert exchange([1], [3]) == "NO"


def test_single_even_lst1_single_odd_lst2():
    assert exchange([2], [3]) == "YES"


def test_lst1_all_odd_lst2_all_odd():
    assert exchange([1, 3, 5], [7, 9, 11]) == "NO"


def test_negatives_are_even_when_even():
    # -2, -4 are even (Python: -2 % 2 == 0)
    assert exchange([-2, -4], [-1, -3]) == "YES"


def test_negative_odd_elements():
    # -1, -3 are odd; need evens from lst2
    assert exchange([-1, -3], [2, 4]) == "YES"
    assert exchange([-1, -3], [1, 3]) == "NO"


def test_negative_even_swap_needed():
    assert exchange([-1, 2], [-4, -5]) == "YES"


def test_zeros_are_even():
    assert exchange([1, 3], [0, 0]) == "YES"
    assert exchange([0, 0], [1, 3]) == "YES"


def test_equality_boundary_odd_equals_even():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_one_short_boundary():
    assert exchange([1, 3, 5], [2, 4]) == "NO"


def test_mixed_lists():
    assert exchange([1, 2, 3], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3], [1, 3, 5]) == "NO"


def test_large_lists():
    lst1 = [1] * 50 + [2] * 10  # 50 odds
    lst2 = [2] * 50 + [1] * 5   # 50 evens
    assert exchange(lst1, lst2) == "YES"
    lst2_short = [2] * 49
    assert exchange(lst1, lst2_short) == "NO"


def test_lengths_differ():
    assert exchange([1, 1, 1, 1], [2, 2, 2, 2, 2, 2]) == "YES"
    assert exchange([1, 1, 1, 1], [2, 2, 2]) == "NO"


def test_lst2_contributes_odds_only():
    assert exchange([2, 4, 6, 8], [1, 3, 5, 7, 9]) == "YES"
