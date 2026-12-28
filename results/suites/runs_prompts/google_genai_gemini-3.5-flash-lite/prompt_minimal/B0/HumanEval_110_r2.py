import pytest
from solution import exchange

def test_exchange_already_all_even():
    # lst1 already has only even numbers
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_possible():
    # lst1 has odd numbers, lst2 has enough even numbers to replace them
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_impossible():
    # lst1 has odd numbers, but lst2 doesn't have enough even numbers
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_all_odds_in_lst1_and_enough_evens_in_lst2():
    # 3 odds in lst1, 3 evens in lst2
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"

def test_exchange_all_odds_in_lst1_and_not_enough_evens_in_lst2():
    # 3 odds in lst1, only 2 evens in lst2
    assert exchange([1, 3, 5], [2, 4, 1]) == "NO"

def test_exchange_single_element_lists_yes():
    assert exchange([1], [2]) == "YES"

def test_exchange_single_element_lists_no():
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [1]) == "YES"
