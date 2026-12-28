from solution import *


def test_docstring_example_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_docstring_example_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_in_lst1_no_odds_needed():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_single_odd_lst1_single_even_lst2():
    assert exchange([1], [2]) == "YES"


def test_single_odd_lst1_no_even_lst2():
    assert exchange([1], [3]) == "NO"


def test_even_lst1_with_even_available():
    assert exchange([2], [4]) == "YES"


def test_two_odds_one_even_not_enough():
    assert exchange([1, 3], [2, 5]) == "NO"


def test_two_odds_two_evens_exact():
    assert exchange([1, 3], [2, 4]) == "YES"


def test_more_evens_than_odds():
    assert exchange([1, 2], [2, 4, 6, 8]) == "YES"


def test_lst1_all_odd_lst2_empty_is_not_enough():
    assert exchange([1, 3, 5], []) == "NO"


def test_lst2_mixed_parity():
    # 4 odds in lst1, only 3 evens in lst2 -> not enough
    assert exchange([1, 3, 5, 7], [2, 4, 6, 7]) == "NO"
    # 3 odds in lst1, 3 evens in lst2 -> exactly enough
    assert exchange([1, 3, 5], [2, 4, 6, 7]) == "YES"
    # 4 odds in lst1, 3 evens in lst2 -> not enough
    assert exchange([1, 3, 5, 7], [2, 4, 6, 9]) == "NO"


def test_negative_numbers():
    # -2 % 2 == 0 in Python, so -2 counts as even; -3 % 2 == 1 so -3 counts as odd
    assert exchange([-3], [-2]) == "YES"
    assert exchange([-3], [-1]) == "NO"
    assert exchange([-2, -4], [-1, -3]) == "YES"


def test_zero_is_even():
    assert exchange([1], [0]) == "YES"
    assert exchange([0, 0], [1, 3]) == "YES"


def test_large_numbers():
    assert exchange([999999999999, 1000000000000], [2000000000000, 3]) == "YES"
    assert exchange([999999999999, 999999999997], [2000000000000, 3]) == "NO"
