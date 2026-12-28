import pytest
from solution import exchange

def test_exchange_already_all_even():
    # lst1 already has only even numbers
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_possible():
    # Example from docstring: 2 odds in lst1 need to be replaced, lst2 has 2 evens available
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_not_possible():
    # Example from docstring: 2 odds in lst1, but lst2 has 0 evens available
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_exact_even_count():
    # Number of odd elements in lst1 equals number of even elements in lst2
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"

def test_exchange_insufficient_evens():
    # Number of odd elements in lst1 exceeds number of even elements in lst2
    assert exchange([1, 3, 5, 7], [2, 4]) == "NO"

def test_exchange_single_element_lists_yes():
    assert exchange([1], [2]) == "YES"

def test_exchange_single_element_lists_no():
    assert exchange([1], [1]) == "NO"
