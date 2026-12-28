import pytest
from solution import exchange

def test_exchange_already_all_even():
    # lst1 already has only even numbers
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_possible():
    # lst1 has odd numbers, lst2 has enough even numbers to replace them
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_possible_all_odds_swapped():
    # all elements in lst1 are odd, and lst2 has enough even numbers
    assert exchange([1, 3, 5], [2, 4, 6, 8]) == "YES"

def test_exchange_impossible():
    # lst2 does not have enough even numbers to replace odd numbers in lst1
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_impossible_no_evens_in_lst2():
    # lst1 has odd numbers, but lst2 has no even numbers at all
    assert exchange([1, 3], [1, 3, 5]) == "NO"

def test_exchange_exact_even_count():
    # number of odds in lst1 equals number of evens in lst2
    assert exchange([1, 3], [2, 4]) == "YES"

def test_exchange_single_element_lists_yes():
    assert exchange([1], [2]) == "YES"

def test_exchange_single_element_lists_no():
    assert exchange([1], [1]) == "NO"
