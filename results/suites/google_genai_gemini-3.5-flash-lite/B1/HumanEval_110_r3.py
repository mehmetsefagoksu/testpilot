import pytest
from solution import exchange

def test_example_1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_example_2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_already_all_even():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exact_evens_available():
    # 2 odd numbers in lst1, 2 even numbers in lst2
    assert exchange([1, 3], [2, 4]) == "YES"

def test_more_evens_available():
    # 1 odd number in lst1, 3 even numbers in lst2
    assert exchange([1], [2, 4, 6]) == "YES"

def test_fewer_evens_available():
    # 2 odd numbers in lst1, 1 even number in lst2
    assert exchange([1, 3], [2]) == "NO"

def test_all_odd_lst1_no_evens_lst2():
    assert exchange([1, 3, 5], [1, 3, 5]) == "NO"

def test_negative_numbers():
    assert exchange([-1, -2, -3], [-2, -4]) == "YES"
    assert exchange([-1, -3], [-2]) == "NO"
