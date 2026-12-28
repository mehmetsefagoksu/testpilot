import pytest
from solution import exchange

def test_example_1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_example_2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_already_all_even():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_not_enough_evens():
    assert exchange([1, 3, 5], [2]) == "NO"

def test_enough_evens():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"
